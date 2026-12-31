#!/usr/bin/env python
# _*_coding:utf-8_*_

"""
@Time     : 2023/8/9 13:40
@Author   : ji hao ran
@File     : pagination.py
@Project  : StreamlitAntdComponents
@Software : PyCharm
"""
import hashlib
import inspect
import json

from ..utils import *


def _implicit_pagination_key(kw: dict) -> str:
    """Stable key so an unkeyed remount can receive the current Streamlit value.

    Passing the current page through ``stValue`` would change an unkeyed
    component identity, because Streamlit hashes component arguments when no
    key is set. A key derived from the call site keeps identity stable and lets
    ``component()`` forward the stored page as ``stValue``.
    """
    # currentframe -> this helper -> pagination() -> caller
    frame = inspect.currentframe().f_back.f_back
    stable = {k: kw[k] for k in sorted(kw) if k != "stValue"}
    digest = hashlib.sha1(
        json.dumps(stable, sort_keys=True, default=str).encode()
    ).hexdigest()[:10]
    return f"_sac_pagination_{frame.f_code.co_filename}_{frame.f_lineno}_{digest}"


def pagination(
        total: int = 100,
        index: int = 1,
        page_size: int = 10,
        align: Align = 'start',
        size: Union[MantineSize, int] = 'md',
        radius: Union[MantineSize, int] = 'md',
        variant: Literal['outline', 'light', 'filled'] = 'outline',
        color: Union[MantineColor, str] = None,
        previous: str = None,
        next: str = None,
        disabled: bool = False,
        jump: bool = False,
        simple: bool = False,
        show_total: bool = False,
        on_change: Callable = None,
        args: Tuple[Any, ...] = None,
        kwargs: Dict[str, Any] = None,
        key=None,
) -> float:
    """antd design pagination https://ant.design/components/pagination

    :param total: total number of data items
    :param index: default initial page number
    :param page_size: number of data items per page
    :param align: pagination align
    :param size: pagination size,support mantine size and int in px
    :param radius: pagination radius,support mantine size and int in px
    :param variant: pagination variant
    :param color: pagination color,default streamlit primary color,support mantine color, hex and rgb color
    :param previous: pagination previous button text
    :param next: pagination next button text
    :param disabled: disable pagination status
    :param jump: determine whether you can jump to pages directly
    :param simple: simple mode
    :param show_total: To display the total number and range
    :param on_change: pagination change callback
    :param args: callback args
    :param kwargs: callback kwargs
    :param key: component key
    :return: select page number
    """
    # wrap callback for Streamlit's official on_change API
    on_change = register(key, on_change, args, kwargs)
    # pass component id and params to frontend
    kw = update_kw(locals())
    # Unkeyed widgets cannot receive a changing stValue without resetting.
    # Bind a stable key so a remount restores the stored page.
    widget_key = key if key is not None else _implicit_pagination_key(kw)
    return component(id=get_func_name(), kw=kw, default=index, key=widget_key, on_change=on_change)
