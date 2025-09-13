import configparser
import os

config = configparser.ConfigParser()
config.read(os.path.join(os.path.dirname(__file__), "data/config.ini"))

OPERATOR_ADD = config["OPERATORS"].get("GSTR_OPERATOR_ADD", "+")
OPERATOR_SUBTRACT = config["OPERATORS"].get("GSTR_OPERATOR_SUBTRACT", "-")
OPERATOR_DIVIDE = config["OPERATORS"].get("GSTR_OPERATOR_DIVIDE", "-")
OPERATOR_MULTIPLY = config["OPERATORS"].get("GSTR_OPERATOR_MULTIPLY", "-")