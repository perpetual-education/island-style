(comment) @comment

(element (start_tag) @around_php.punctuation)
(element (end_tag) @around_php.punctuation)
(element (self_closing_tag) @around_php.punctuation)
(tag_name) @around_php.tag
(attribute_name) @around_php.attribute
(attribute (quoted_attribute_value) @around_php.string)
(attribute (attribute_value) @around_php.string)

(script_element (start_tag) @wall)
(script_element (end_tag) @wall)
(script_element (start_tag (tag_name) @wall))
(script_element (end_tag (tag_name) @wall))
(script_element (start_tag (attribute (attribute_name) @around_php.attribute)))
(script_element (start_tag (attribute (quoted_attribute_value) @around_php.string)))

(style_element (start_tag) @wall)
(style_element (end_tag) @wall)
(style_element (start_tag (tag_name) @wall))
(style_element (end_tag (tag_name) @wall))
(style_element (start_tag (attribute (attribute_name) @around_php.attribute)))
(style_element (start_tag (attribute (quoted_attribute_value) @around_php.string)))

(doctype) @wall
