(comment) @php.comment

(name) @php
(variable_name) @php.variable
[(string) (encapsed_string) (heredoc) (nowdoc_body)] @php.string
[(integer) (float)] @php.number
[(boolean) (null)] @php.keyword

(function_call_expression function: (name) @php.function)
(function_call_expression function: (qualified_name (name) @php.function))
(member_call_expression name: (name) @php.function)
(scoped_call_expression name: (name) @php.function)
(function_definition name: (name) @php.function)
(method_declaration name: (name) @php.function)

[
	"abstract" "and" "as" "break" "case" "catch" "class" "clone" "const" "continue" "default" "do" "echo"
	"else" "elseif" "endfor" "endforeach" "endif" "endswitch" "endwhile" "enum" "extends" "final" "finally"
	"fn" "for" "foreach" "function" "global" "if" "implements" "include" "include_once" "instanceof"
	"interface" "match" "namespace" "new" "or" "print" "private" "protected" "public" "readonly" "require"
	"require_once" "return" "static" "switch" "throw" "trait" "try" "use" "while" "yield"
] @php.keyword

["(" ")" "[" "]" "{" "}" ";" "," ":"] @php.punctuation

[
	"=" "=>" "->" "??" "." ".=" "+" "-" "*" "/" "%" "==" "===" "!=" "!==" "<" ">" "<=" ">="
	"&&" "||" "!" "?" "+=" "-=" "++" "--"
] @php.operator

(php_tag) @php.tag
(php_end_tag) @php.tag
