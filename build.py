from generate import graph
from generate import output
import os

SPECIAL_DIRS = ['javascript', 'images', 'logos', 'table-data']
IGNORE_DIRS = ['table-data']
ROOT_SPECIAL_DIRS = 'root_specials'


def generate(production, build_name=None):
    content_graph = graph.build_content_graph(SPECIAL_DIRS)
    output.html(content_graph, SPECIAL_DIRS, IGNORE_DIRS, ROOT_SPECIAL_DIRS, production, build_name)
    print("EDB generated successfully.")


if __name__ == "__main__":
    generate(False)
