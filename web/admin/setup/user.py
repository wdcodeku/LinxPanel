# coding:utf-8

# ---------------------------------------------------------------------------------
# LinxPanel
# ---------------------------------------------------------------------------------
# copyright (c) 2018-∞(https://github.com/midoks/LinxPanel) All rights reserved.
# ---------------------------------------------------------------------------------
# Author: midoks <midoks@163.com>
# ---------------------------------------------------------------------------------

from flask import request


import core.mw as mw
import thisdb

# 初始化用户信息
def init_admin_user():
    thisdb.initAdminUser()
    return True

