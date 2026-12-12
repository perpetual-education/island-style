(comment) @js.comment

(identifier) @js.variable
[(property_identifier) (shorthand_property_identifier)] @js.property
[(string) (template_string)] @js.string
[(number) (true) (false) (null) (undefined)] @js.number

(call_expression function: (identifier) @js.function)
(call_expression function: (member_expression property: (property_identifier) @js.function))
(function_declaration name: (identifier) @js.function)
(method_definition name: (property_identifier) @js.function)

[
	"as" "async" "await" "break" "case" "catch" "class" "const" "continue" "debugger" "default" "delete"
	"do" "else" "export" "extends" "finally" "for" "from" "function" "if" "import" "in" "instanceof"
	"let" "new" "of" "return" "static" "switch" "throw" "try" "typeof" "var" "void" "while" "yield"
] @js.keyword

["(" ")" "[" "]" "{" "}" ";" "," "." ":"] @js.punctuation
(template_substitution ["${" "}"] @js.punctuation)

[
	"=" "==" "===" "!=" "!==" "+" "-" "*" "/" "%" "&&" "||" "!" "??" "?" "?." "=>" "<" ">" "<=" ">="
	"+=" "-=" "++" "--"
] @js.operator

(import_statement ["import" "from" ";"] @plain)
(import_statement source: (string) @plain)
(import_statement (import_clause (named_imports ["{" "}" ","] @plain)))
(import_statement (import_clause (named_imports (import_specifier (identifier) @plain))))
(import_statement (import_clause (identifier) @plain))
