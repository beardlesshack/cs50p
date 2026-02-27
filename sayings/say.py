import sys # for command line arguments

from sayings import hello # we just made this module called sayings


if len(sys.argv) ==2:
    hello(sys.argv[1])
