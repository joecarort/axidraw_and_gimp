#!/usr/bin/env python
# -*- encoding: utf-8 -#-

'''
font_table.py

Run this demo by calling: python font_table.py

Demonstrates minimal use of the Hershey Advanced Python API to generate
a font table.

---------------------------------------------------------------------


About this example script:

This example script is open source software, written and maintained by Evil Mad
Scientist and released under the MIT license, in support of AxiDraw applications.

The AxiDraw writing and drawing machine is a product of Evil Mad Scientist
Laboratories. https://axidraw.com   https://shop.evilmadscientist.com


Additional AxiDraw documentation is available at http://axidraw.com/docs

AxiDraw owners may request technical support for this software through our
github issues page, or by contacting us directly at:
https://shop.evilmadscientist.com/contact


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
# Initialize class without an argument to use a default (A4, blank) SVG file.
hadv = hta.Setup()
hadv.options.mode = "font_table"
hadv.options.sample_text = "Sphinx of black quartz, judge my vow."
svg_out = hadv.run()

# svg_out is a string containing the contents of an SVG file, with
# rendered stroke text.


if svg_out is not None:
    print("\nRender complete. Saving output file font_table.svg")

    output_file = open("font_table.svg", "w")
    output_file.write(svg_out)
    output_file.close()
else:
    print("\nNo SVG output generated; not saving a file.")
