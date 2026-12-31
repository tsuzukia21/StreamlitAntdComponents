#!/usr/bin/env python
# _*_coding:utf-8_*_

"""
@Time     : 2023/7/21 11:51
@Author   : ji hao ran
@File     : callback.py
@Project  : StreamlitAntdComponents
@Software : PyCharm
"""


def register(key, callback, args, kwargs):
    """Wrap a user callback for Streamlit's official component on_change API.

    Streamlit invokes custom-component ``on_change`` with no arguments, so the
    wrapper restores the public ``args`` / ``kwargs`` behavior.
    """
    if callback is None:
        return None
    assert key is not None, 'Please set a key in component !'
    callback_args = tuple(args) if args is not None else ()
    callback_kwargs = dict(kwargs) if kwargs is not None else {}

    def _callback():
        callback(*callback_args, **callback_kwargs)

    return _callback
