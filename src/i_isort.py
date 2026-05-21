import sys
import os
import json


def describe_environment():
    return [sys.version, os.sep, json.dumps({})]
