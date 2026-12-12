(comment) @comment

(element (start_tag) @html.punctuation)
(element (end_tag) @html.punctuation)
(element (self_closing_tag) @html.punctuation)
(tag_name) @html.tag
(attribute_name) @html.attribute
(attribute (quoted_attribute_value) @html.string)
(attribute (attribute_value) @html.string)

(script_element (start_tag) @wall)
(script_element (end_tag) @wall)
(script_element (start_tag (tag_name) @wall))
(script_element (end_tag (tag_name) @wall))
(script_element (start_tag (attribute (attribute_name) @html.attribute)))
(script_element (start_tag (attribute (quoted_attribute_value) @html.string)))

(style_element (start_tag) @wall)
(style_element (end_tag) @wall)
(style_element (start_tag (tag_name) @wall))
(style_element (end_tag (tag_name) @wall))
(style_element (start_tag (attribute (attribute_name) @html.attribute)))
(style_element (start_tag (attribute (quoted_attribute_value) @html.string)))

(doctype) @wall
