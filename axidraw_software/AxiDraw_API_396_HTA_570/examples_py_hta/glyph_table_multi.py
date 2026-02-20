#!/usr/bin/env python
# -*- encoding: utf-8 -#-

'''
glyph_table_multi.py

Run this demo by calling: python glyph_table_multi.py

Demonstrates use of the Hershey Advanced Python API to generate
several glyph tables for different fonts. Running this script will
generate several output files in the directory where it is run.

This example principally shows an example of calling the load_svg_doc() and
run() functions repeatedly within the same script.


---------------------------------------------------------------------

About this example script:

This example script is open source software, written and maintained by Evil Mad
Scientist and released under the MIT license, in support of AxiDraw applications.

The AxiDraw writing and drawing machine is a product of Evil Mad Scientist
Laboratories. https://axidraw.com   https://shop.evilmadscientist.com


Additional AxiDraw documentation is available at http://axidraw.com/docs

AxiDraw owners may request technical support for this software
by contacting us at: https://shop.evilmadscientist.com/contact


---------------------------------------------------------------------


Copyright 2023 Windell H. Oskay, Evil Mad Scientist Laboratories

The MIT License (MIT)

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

'''

import hta
font_face_list = ["EMSDelight", "EMSBrush", "EMSBird"]

hta_class = hta.Setup() # Initialize class

hta_class.options.mode = "glyph_table"

for font_name in font_face_list:

    hta_class.options.font_face = font_name
    hta_class.load_svg_doc()    # Load a new, blank document to render the table on
    svg_out = hta_class.run()   # Render the glyph table, collect the output

    # svg_out is a string containing the contents of an SVG file,
    # that represents the rendered glyph table.

    if svg_out is not None:
        FILE_NAME = "Glyph_table-" + font_name + ".svg"
        print("Render complete. Saving output file " + FILE_NAME)

        output_file = open(FILE_NAME, "w")
        output_file.write(svg_out)
        output_file.close()
    else:
        print("\nNo SVG output generated; not saving a file.")
