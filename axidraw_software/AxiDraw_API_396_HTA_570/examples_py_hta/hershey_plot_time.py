#!/usr/bin/env python
# -*- encoding: utf-8 -#-

'''
hershey_plot_time.py


Demonstrate use of the Hershey Advanced Python API in combination with the AxiDraw
Python API.

Run this demo by calling: python hershey_plot_time.py


Loads an example SVG file ("HTA_trivial.svg") that contains plain text and renders it
using Hershey Advanced. Then, plot the resulting SVG using the AxiDraw module in
Preview mode, reporting the time that it will take to plot.

The AxiDraw module will print statistics, but it also populates a variable
with the elapsed time, that we read out and print separately.


AxiDraw python API documentation is hosted at: https://axidraw.com/doc/py_api/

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
import hta # Hershey Advanced python module
from pyaxidraw import axidraw # AxiDraw python module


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

hadv = hta.Setup(FILE) # Configure Hershey Advanced with this example input file
svg_out = hadv.run()    # svg_out is the rendered result from Hershey Advanced

ad = axidraw.AxiDraw()    # Create class instance
ad.plot_setup(svg_out)    # Parse the input file
ad.options.preview  = True
ad.options.report_time = True # Enable time estimates
ad.plot_run()   # plot the document

print_time_seconds = ad.time_estimate
print(f"Estimated print time: {print_time_seconds} s")
