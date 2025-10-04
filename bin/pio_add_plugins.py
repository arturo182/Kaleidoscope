Import('env')
import os
from os.path import join, dirname

plugins_dir = join(os.getcwd(), '..', 'plugins')

for plugin in os.listdir(plugins_dir):
    src_path = join(plugins_dir, plugin, 'src')
    env.Append(CPPPATH=[src_path])
