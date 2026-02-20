#!/usr/bin/env python
# -*- encoding: utf-8 -#-

'''
list_fonts.py

Run this demo by calling: python list_fonts.py

Demonstrates minimal use of the Hershey Advanced Python API to list available SVG fonts.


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

hadv = hta.Setup()
available_fonts = hadv.list_fonts()

print("List of available fonts:")
for font in available_fonts:
    print(str(font))
