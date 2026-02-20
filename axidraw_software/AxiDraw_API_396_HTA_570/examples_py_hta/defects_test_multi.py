#!/usr/bin/env python
# -*- encoding: utf-8 -#-

'''
defects_test_multi.py

Run this demo by calling: python defects_test_multi.py

Demonstrates use of the Hershey Advanced Python API to generate
several output files, showing a range of different values of the baseline_var option.

Running this script will generate several output files in the directory where it is run.

This example principally shows examples of applying options that (1) apply across several
documents being rendered and (2) changing option values between rendering of additional documents.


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

import sys
import os.path
import hta


# Try a few different possible locations for our file, so that this can be
# called from either the root or examples directory, or if you're
# in the same directory with the test file.

LOCATION1 = "test/assets/HTA_trivial.svg"
LOCATION2 = "../test/assets/HTA_trivial.svg"
LOCATION3 = "HTA_trivial.svg"

FILE = None

if os.path.exists(LOCATION1):
    FILE = LOCATION1
if os.path.exists(LOCATION2):
    FILE = LOCATION2
if os.path.exists(LOCATION3):
    FILE = LOCATION3

# The above code, starting with "LOCATION1" can all be replaced by a single
# line, if you already know where the file is. This can be as simple as:
# file = "AxiDraw_trivial.svg"

if not FILE:
    print("Unable to locate example file; exiting.")
    sys.exit()

hta_class = hta.Setup() # Initialize class

# Set some options that will apply across rendering multiple documents:
hta_class.options.enable_defects = True
hta_class.options.kern_var = 0
hta_class.options.indent_var = 0
hta_class.options.size_var = 0
hta_class.options.font_face = "EMSNixish"

defect_scale_values = [0, 25, 50, 100]

for defect_scale in defect_scale_values:

    # Use a different value of baseline_var, each time:
    hta_class.options.baseline_var = defect_scale

    hta_class.load_svg_doc(FILE)    # Load the HTA_trivial sample SVG document
    svg_out = hta_class.run()       # Render the stroke text

    # svg_out is a string containing the contents of an SVG file,
    # that represents the rendered glyph table.

    if svg_out is not None:
        FILE_NAME = "defects_test-" + str(defect_scale) + ".svg"
        print("Render complete. Saving output file " + FILE_NAME)

        output_file = open(FILE_NAME, "w")
        output_file.write(svg_out)
        output_file.close()
    else:
        print("\nNo SVG output generated; not saving a file.")
