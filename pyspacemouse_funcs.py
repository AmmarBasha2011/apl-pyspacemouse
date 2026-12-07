"""مولّد تلقائياً — مكتبة pyspacemouse لـ APL.

مكتبة pyspacemouse للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية pyspacemouse، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PYSPACEMOUSE_FUNCS = {
    "بيسباسيماوس_أنواع_اكسيس_سبيك": "pyspacemouse.types.AxisSpec",
    "بيسباسيماوس_أنواع_اكسيس_كونفينتيون": "pyspacemouse.types.AxisConvention",
    "بيسباسيماوس_أنواع_بوتون_حالة": "pyspacemouse.types.ButtonState",
    "بيسباسيماوس_أنواع_بوتون_سبيك": "pyspacemouse.types.ButtonSpec",
    "بيسباسيماوس_أنواع_ديفيك_معلومات": "pyspacemouse.types.DeviceInfo",
    "بيسباسيماوس_أنواع_ديفيك_معلومات_جلب_بوتون_اسم": "pyspacemouse.types.DeviceInfo.get_button_name",
    "بيسباسيماوس_أنواع_سباك_ماوس_حالة": "pyspacemouse.types.SpaceMouseState",
    "بيسباسيماوس_أنواع_سباك_ماوس_حالة_يملك_موتيون": "pyspacemouse.types.SpaceMouseState.has_motion",
    "بيسباسيماوس_إعداد_هيلبيرس_إنشاء_ديفيك_معلومات": "pyspacemouse.config_helpers.create_device_info",
    "بيسباسيماوس_إعداد_هيلبيرس_ابلي_اكسيس_كونفينتيون": "pyspacemouse.config_helpers.apply_axis_convention",
    "بيسباسيماوس_إعداد_هيلبيرس_موديفي_ديفيك_معلومات": "pyspacemouse.config_helpers.modify_device_info",
    "بيسباسيماوس_ابي_افتح": "pyspacemouse.api.open",
    "بيسباسيماوس_ابي_افتح_حسب_مسار": "pyspacemouse.api.open_by_path",
    "بيسباسيماوس_ابي_افتح_ويث_إعداد": "pyspacemouse.api.open_with_config",
    "بيسباسيماوس_ابي_جلب_سوبورتيد_ديفيسيس": "pyspacemouse.api.get_supported_devices",
    "بيسباسيماوس_ابي_جلب_كل_هيد_ديفيسيس": "pyspacemouse.api.get_all_hid_devices",
    "بيسباسيماوس_ابي_جلب_كونيكتيد_ديفيسيس": "pyspacemouse.api.get_connected_devices",
    "بيسباسيماوس_ابي_جلب_كونيكتيد_ديفيسيس_حسب_مسار": "pyspacemouse.api.get_connected_devices_by_path",
    "بيسباسيماوس_بيسباسيماوس_كلي_برينت_فيرسيون_كلي": "pyspacemouse.pyspacemouse_cli.print_version_cli",
    "بيسباسيماوس_بيسباسيماوس_كلي_تيست_كونيكت_كلي": "pyspacemouse.pyspacemouse_cli.test_connect_cli",
    "بيسباسيماوس_بيسباسيماوس_كلي_قائمة_سباسيماوس_كلي": "pyspacemouse.pyspacemouse_cli.list_spacemouse_cli",
    "بيسباسيماوس_بيسباسيماوس_كلي_قائمة_سوبورتيد_ديفيسيس_كلي": "pyspacemouse.pyspacemouse_cli.list_supported_devices_cli",
    "بيسباسيماوس_بيسباسيماوس_كلي_قائمة_كل_هيد_ديفيسيس_كلي": "pyspacemouse.pyspacemouse_cli.list_all_hid_devices_cli",
    "بيسباسيماوس_بيسباسيماوس_كلي_مين": "pyspacemouse.pyspacemouse_cli.main",
    "بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك": "pyspacemouse.device.SpaceMouseDevice",
    "بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_أغلق": "pyspacemouse.device.SpaceMouseDevice.close",
    "بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_افتح": "pyspacemouse.device.SpaceMouseDevice.open",
    "بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_اقرأ": "pyspacemouse.device.SpaceMouseDevice.read",
    "بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_امسح_كالباكس": "pyspacemouse.device.SpaceMouseDevice.clear_callbacks",
    "بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_جلب_بوتون_اسم": "pyspacemouse.device.SpaceMouseDevice.get_button_name",
    "بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_ديسكريب_كونيكتيون": "pyspacemouse.device.SpaceMouseDevice.describe_connection",
    "بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_ضبط_إعداد": "pyspacemouse.device.SpaceMouseDevice.set_config",
    "بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_ضبط_ليد": "pyspacemouse.device.SpaceMouseDevice.set_led",
    "بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_كونفيجور": "pyspacemouse.device.SpaceMouseDevice.configure",
    "بيسباسيماوس_كالباكس_إعداد": "pyspacemouse.callbacks.Config",
    "بيسباسيماوس_كالباكس_بوتون_رد_نداء": "pyspacemouse.callbacks.ButtonCallback",
    "بيسباسيماوس_كالباكس_دوف_رد_نداء": "pyspacemouse.callbacks.DofCallback",
    "بيسباسيماوس_لودير_حمّل_ديفيك_سبيكس": "pyspacemouse.loader.load_device_specs",
    "بيسباسيماوس_وتيلس_برينت_بوتونس": "pyspacemouse.utils.print_buttons",
    "بيسباسيماوس_وتيلس_برينت_حالة": "pyspacemouse.utils.print_state",
    "بيسباسيماوس_وتيلس_سيلينت_رد_نداء": "pyspacemouse.utils.silent_callback",
}

PYSPACEMOUSE_CONSTS = {
    "بيسباسيماوس_أنواع_اكسيس_كونفينتيون_HID": "pyspacemouse.types.AxisConvention.HID",
    "بيسباسيماوس_أنواع_اكسيس_كونفينتيون_HID_Z_UP": "pyspacemouse.types.AxisConvention.HID_Z_UP",
    "بيسباسيماوس_أنواع_اكسيس_كونفينتيون_ROS": "pyspacemouse.types.AxisConvention.ROS",
    "بيسباسيماوس_أنواع_اكسيس_كونفينتيون_UNITY": "pyspacemouse.types.AxisConvention.UNITY",
    "بيسباسيماوس_أنواع_اكسيس_كونفينتيون_ليجاسي": "pyspacemouse.types.AxisConvention.LEGACY",
    "بيسباسيماوس_ديفيك_TYPE_تشيكينج": "pyspacemouse.device.TYPE_CHECKING",
    "بيسباسيماوس_كالباكس_TYPE_تشيكينج": "pyspacemouse.callbacks.TYPE_CHECKING",
    "بيسباسيماوس_وتيلس_TYPE_تشيكينج": "pyspacemouse.utils.TYPE_CHECKING",
}

IMPORT_MODULES = ['pyspacemouse', 'pyspacemouse.api', 'pyspacemouse.callbacks', 'pyspacemouse.config_helpers', 'pyspacemouse.device', 'pyspacemouse.loader', 'pyspacemouse.pyspacemouse_cli', 'pyspacemouse.types', 'pyspacemouse.utils']
IMPORT_CHECK = r"(?<![\w.])(?:pyspacemouse)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PYSPACEMOUSE_HELP = [
    "# pyspacemouse - مكتبة pyspacemouse للغة APL",
]

_PYSPACEMOUSE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _pyspacemouse_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PYSPACEMOUSE_CONSTS:
        return PYSPACEMOUSE_CONSTS[word]
    if word in PYSPACEMOUSE_FUNCS:
        return PYSPACEMOUSE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PYSPACEMOUSE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PYSPACEMOUSE_TOKEN.sub(_pyspacemouse_replace, text)
