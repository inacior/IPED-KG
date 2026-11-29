import java.io.*;
import java.net.URI;
import java.nio.charset.StandardCharsets;
import java.nio.file.*;
import java.util.*;
import javax.tools.*;
import com.sun.source.tree.*;
import com.sun.source.util.*;

/** Syntax-only inventory: javac parses sources without resolving dependencies. JDK 17+. */
public class JavaInventory {
    static PrintWriter out = new PrintWriter(new OutputStreamWriter(System.out, StandardCharsets.UTF_8));
    static String json(Object obj) {
        if (obj == null) return "null";
        if (obj instanceof Number || obj instanceof Boolean) return obj.toString();
        if (obj instanceof Map<?, ?>) {
            List<String> parts = new ArrayList<>();
            ((Map<?, ?>) obj).forEach((k, v) -> parts.add(json(k.toString()) + ":" + json(v)));
            return "{" + String.join(",", parts) + "}";
        }
        if (obj instanceof Iterable<?>) {
            List<String> parts = new ArrayList<>();
            for (Object value : (Iterable<?>) obj) parts.add(json(value));
            return "[" + String.join(",", parts) + "]";
        }
        StringBuilder b = new StringBuilder("\"");
        for (char c : obj.toString().toCharArray()) {
            switch (c) {
                case '\\': b.append("\\\\"); break;
                case '"': b.append("\\\""); break;
                case '\n': b.append("\\n"); break;
                case '\r': b.append("\\r"); break;
                case '\t': b.append("\\t"); break;
                default: if (c < 32) b.append(String.format("\\u%04x", (int)c)); else b.append(c);
            }
        }
        return b.append('"').toString();
    }
    static class Source extends SimpleJavaFileObject {
        final String text;
        Source(Path path) throws IOException {
            super(path.toUri(), Kind.SOURCE);
            text = Files.readString(path, StandardCharsets.UTF_8).replace('\ufeff', ' ');
        }
        public CharSequence getCharContent(boolean ignoreEncodingErrors) { return text; }
    }
    static class Inventory extends TreePathScanner<Void, Void> {
        final CompilationUnitTree unit;
        final SourcePositions positions;
        final String path;
        final Deque<String> owners = new ArrayDeque<>();
        String method = "";
        Inventory(CompilationUnitTree unit, Trees trees, Path root) {
            this.unit = unit; this.positions = trees.getSourcePositions();
            path = root.relativize(Paths.get(unit.getSourceFile().toUri())).toString().replace('\\','/');
        }
        Map<String,Object> record(String kind, Tree tree) {
            Map<String,Object> m = new LinkedHashMap<>();
            m.put("kind", kind); m.put("path", path);
            long pos = positions.getStartPosition(unit, tree);
            m.put("line", pos < 0 ? 1 : unit.getLineMap().getLineNumber(pos));
            m.put("owner", owners.isEmpty() ? "" : owners.peek());
            m.put("method", method);
            return m;
        }
        void emit(Map<String,Object> m) { out.println(json(m)); }
        @Override public Void visitCompilationUnit(CompilationUnitTree t, Void p) {
            Map<String,Object> m = record("source", t);
            m.put("package", t.getPackageName() == null ? "" : t.getPackageName().toString());
            m.put("imports", t.getImports().stream().map(Object::toString).map(String::trim).toList());
            emit(m); return super.visitCompilationUnit(t,p);
        }
        @Override public Void visitClass(ClassTree t, Void p) {
            String name = t.getSimpleName().toString();
            if (name.isEmpty()) name = "<anonymous@" + record("", t).get("line") + ">";
            String parent = owners.isEmpty() ? (unit.getPackageName() == null ? "" : unit.getPackageName() + ".") : owners.peek() + "$";
            String full = parent + name;
            Map<String,Object> m = record("type",t);
            m.put("name",name); m.put("qualified_name",full); m.put("type_kind",t.getKind().toString());
            m.put("modifiers",t.getModifiers().toString().trim());
            m.put("extends",t.getExtendsClause() == null ? null : t.getExtendsClause().toString());
            boolean isInterface=t.getKind()==Tree.Kind.INTERFACE || t.getKind()==Tree.Kind.ANNOTATION_TYPE;
            m.put("implements",isInterface?List.of():t.getImplementsClause().stream().map(Object::toString).toList());
            m.put("extends_interfaces",isInterface?t.getImplementsClause().stream().map(Object::toString).toList():List.of());
            m.put("type_parameters",t.getTypeParameters().stream().map(Object::toString).toList());
            emit(m); owners.push(full);
            super.visitClass(t,p); owners.pop(); return null;
        }
        @Override public Void visitVariable(VariableTree t, Void p) {
            Tree parent = getCurrentPath().getParentPath().getLeaf();
            if (parent instanceof ClassTree) {
                Map<String,Object> m = record("field",t);
                m.put("name",t.getName().toString()); m.put("java_type",t.getType() == null ? null : t.getType().toString());
                m.put("modifiers",t.getModifiers().toString().trim());
                m.put("initializer",t.getInitializer() == null ? null : t.getInitializer().toString());
                m.put("enum_constant",((ClassTree)parent).getKind() == Tree.Kind.ENUM && t.getInitializer() instanceof NewClassTree && t.getType().toString().equals(((ClassTree)parent).getSimpleName().toString()));
                emit(m);
            }
            return super.visitVariable(t,p);
        }
        @Override public Void visitMethod(MethodTree t, Void p) {
            String previous=method; method=t.getName().toString();
            Map<String,Object> m=record("method",t);
            m.put("name",method); m.put("return_type",t.getReturnType() == null ? null : t.getReturnType().toString());
            m.put("parameters",t.getParameters().stream().map(Object::toString).toList());
            m.put("modifiers",t.getModifiers().toString().trim());
            emit(m); super.visitMethod(t,p); method=previous; return null;
        }
        @Override public Void visitMethodInvocation(MethodInvocationTree t, Void p) {
            String select=t.getMethodSelect().toString();
            String name=select.substring(select.lastIndexOf('.')+1);
            if (select.matches("MediaType\\.(application|audio|image|video|text|parse)")) {
                Map<String,Object> m=record("mime_expression",t);
                m.put("expression",t.toString()); emit(m);
            }
            if (Set.of("set","add","remove","setExtraAttribute","getExtraAttribute","setField","getField","addFieldValue","getFieldAsString","getFieldAsList","getFieldAsInteger","getFieldAsLong","getFieldAsBoolean","getModelField","getModelFields","getFieldAsModel","getFieldAsModelList","parseEmbedded","shouldParseEmbedded","setMediaType","setParentId","setParentIds","setHash","writeNode","writeRelationship").contains(name)) {
                Map<String,Object> m=record("call",t);
                m.put("select",select); m.put("name",name);
                m.put("arguments",t.getArguments().stream().map(Object::toString).toList()); emit(m);
            }
            return super.visitMethodInvocation(t,p);
        }
        @Override public Void visitLiteral(LiteralTree t, Void p) {
            if(t.getValue() instanceof String && t.getValue().toString().matches("[A-Za-z][A-Za-z0-9!#$&^_.+*-]*/[A-Za-z0-9!#$&^_.+*-]+")) {
                Map<String,Object> m=record("mime_literal",t);
                m.put("value",t.getValue()); emit(m);
            }
            return super.visitLiteral(t,p);
        }
        @Override public Void visitReturn(ReturnTree t, Void p) {
            if (method.equals("getSupportedTypes")) {
                Map<String,Object> m=record("supported_return",t);
                m.put("expression",t.getExpression()==null?null:t.getExpression().toString()); emit(m);
            }
            return super.visitReturn(t,p);
        }
    }
    public static void main(String[] args) throws Exception {
        Path root=Paths.get(args[0]).toAbsolutePath().normalize();
        List<JavaFileObject> files=new ArrayList<>();
        for (String relative:Files.readAllLines(Paths.get(args[1]),StandardCharsets.UTF_8)) files.add(new Source(root.resolve(relative)));
        JavaCompiler compiler=ToolProvider.getSystemJavaCompiler();
        if(compiler==null) throw new IllegalStateException("A full JDK 17+ is required");
        DiagnosticCollector<JavaFileObject> diagnostics=new DiagnosticCollector<>();
        JavacTask task=(JavacTask)compiler.getTask(null,null,diagnostics,List.of("-proc:none","--release","17"),null,files);
        Iterable<? extends CompilationUnitTree> units=task.parse();
        Trees trees=Trees.instance(task);
        for(CompilationUnitTree unit:units) new Inventory(unit,trees,root).scan(unit,null);
        int errors=0;
        for(Diagnostic<? extends JavaFileObject> d:diagnostics.getDiagnostics()) if(d.getKind()==Diagnostic.Kind.ERROR) { System.err.println(d); errors++; }
        out.flush();
        if(errors>0) throw new IllegalStateException(errors+" syntax errors");
    }
}
