import cowsay
import sys
# for using command line arguments

if len(sys.argv) == 2:
    cowsay.trex("Got Milk? " + sys.argv[1])
