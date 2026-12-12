(comment) @css.comment

(plain_value) @css.value
[(integer_value) (float_value) (color_value) (unit)] @css.value
(string_value) @css.string
[(tag_name) (class_name) (id_name) (nesting_selector) (universal_selector) (attribute_name)] @css.selector
(property_name) @css.property
(function_name) @css.function
[(at_keyword) (important)] @css.keyword
["@media" "@import" "@charset" "@namespace" "@supports" "@keyframes" "and" "not" "only" "or"] @css.keyword
["(" ")" "[" "]" "{" "}" ";" "," ":" "::" "."] @css.punctuation

; Custom properties, set and used, are their own thing: pink.
((property_name) @css.variable (#match? @css.variable "^--"))
((plain_value) @css.variable (#match? @css.variable "^--"))
