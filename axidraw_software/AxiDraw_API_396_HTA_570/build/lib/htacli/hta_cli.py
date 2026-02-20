"""
Copyright 2024 Windell H. Oskay, Evil Mad Science LLC
All Rights Reserved

"""
import argparse

from lxml import etree

from hta import hershey_conf
from hta.hershey_options.common_options import add_arguments

from htacli import utils

from hta.plot_utils_import import from_dependency_import # plotink
inkex = from_dependency_import('ink_extensions.inkex')
exit_status = from_dependency_import('ink_extensions_utils.exit_status')

cli_version = "Hershey Advanced Command Line Interface v5.7.0"

quick_help = '''
    Hershey Text Advanced - CLI Interface.
    Provide a SVG file to be parsed.
    Usage: htacli svg_in [OPTIONS]
    For a list of options, call htacli --help
       or read docs_hta/index.html included with this distribution.'''

help_cmd = "htacli --help"

core_argument_names = ["font_face", "letter_spacing", "word_spacing", "enable_defects",
                        "leading_var", "baseline_var", "indent_var", "kern_var", "size_var"]
additional_argument_names = [ "mode", "sample_text", "preserve_text", "rand_seed"]

def _parse_args():
    parser = argparse.ArgumentParser(description=cli_version, usage=quick_help)

    core_arguments = parser.add_argument_group(title="Core Options")
    add_arguments(core_arguments, core_argument_names, {})

    additional_arguments = parser.add_argument_group(title="Additional Options")
    add_arguments(additional_arguments, additional_argument_names, {})


    parser.add_argument("-f", "--config", type=str, dest="config",
                        help="Filename for the custom configuration file.")

    parser.add_argument("-o","--output_file",
                        dest="output_file",
                        help="Optional SVG output file name")

    parser.add_argument("--version",
                        action='store_const', const='True',
                        help="Output the version of htacli")

    flag_args, required_args = parser.parse_known_args()

    no_flag_arg = required_args.pop(0) if len(required_args) > 0 else None
    if len(required_args) != 0:
        print("There are too many arguments or the command is malformed. Try:")
        print("    {}".format(help_cmd))
        quit(1)

    return flag_args, no_flag_arg

def hta_CLI(dev = False):
    ''' The core of htacli '''

    flag_options, no_flag_arg = _parse_args()

    config_dict = utils.load_configs([flag_options.config, 'hta.hershey_conf'])
    combined_config = utils.FakeConfigModule(config_dict)

    from hta.hershey_advanced import HersheyAdv

    hta = HersheyAdv(params = combined_config)
    hta.getoptions([])

    info_mode = "version" if flag_options.version else no_flag_arg
    utils.handle_info_cases(info_mode, quick_help, cli_version,\
                                        "Hershey Advanced", hta.version_string)
    svg_input = no_flag_arg

    utils.check_for_input(svg_input,
        """usage: htacli svg_in [OPTIONS]
    Input file required but not found.
    For help, use: htacli --help""")

    utils.effect_parse(hta, svg_input)

    # if command line specified a config file, import it as a namespace
    config_file = utils.load_config(flag_options.config)
    utils.assign_option_values(hta.options, flag_options, [config_file, hershey_conf.__dict__],\
                               core_argument_names + additional_argument_names)

    exit_status.run(hta.effect)    # Plot the document

    if utils.has_output(hta):
        utils.output_result(flag_options.output_file,
                            etree.tostring(hta.document).decode("utf-8"),
                            always_output=True)

    return hta if dev else None # returning hta is useful for tests

