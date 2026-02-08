# coding:utf-8

# ---------------------------------------------------------------------------------
# LinxPanel
# ---------------------------------------------------------------------------------
# copyright (c) 2018-∞(https://github.com/midoks/LinxPanel) All rights reserved.
# ---------------------------------------------------------------------------------
# Author: midoks <midoks@163.com>
# ---------------------------------------------------------------------------------

from utils.system import monitor


def init_db_system():
	monitor.instance().initDBFile()
	return True