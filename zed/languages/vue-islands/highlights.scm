(comment) @comment

(element (start_tag) @around_vue.punctuation)
(element (end_tag) @around_vue.punctuation)
(element (self_closing_tag) @around_vue.punctuation)
(tag_name) @around_vue.tag
(attribute_name) @around_vue.attribute
(attribute (quoted_attribute_value) @around_vue.string)
(attribute (attribute_value) @around_vue.string)

(script_element (start_tag) @wall)
(script_element (end_tag) @wall)
(script_element (start_tag (tag_name) @wall))
(script_element (end_tag (tag_name) @wall))
(script_element (start_tag (attribute (attribute_name) @around_vue.attribute)))
(script_element (start_tag (attribute (quoted_attribute_value) @around_vue.string)))

(style_element (start_tag) @wall)
(style_element (end_tag) @wall)
(style_element (start_tag (tag_name) @wall))
(style_element (end_tag (tag_name) @wall))
(style_element (start_tag (attribute (attribute_name) @around_vue.attribute)))
(style_element (start_tag (attribute (quoted_attribute_value) @around_vue.string)))

(template_element (start_tag) @wall)
(template_element (end_tag) @wall)
(template_element (start_tag (tag_name) @wall))
(template_element (end_tag (tag_name) @wall))
(template_element (start_tag (attribute (attribute_name) @around_vue.attribute)))
(template_element (start_tag (attribute (quoted_attribute_value) @around_vue.string)))

; Vue's own bits are all green: directives and {{ }}, contents and all.
(directive_attribute) @vue
(directive_attribute (quoted_attribute_value) @vue.island)
(interpolation) @vue.island

; What's on a door that changes meaning (setup, scoped, lang) is Vue's too.
(script_element (start_tag (attribute (attribute_name) @vue.island)))
(style_element (start_tag (attribute (attribute_name) @vue.island)))
(template_element (start_tag (attribute (attribute_name) @vue.island)))
