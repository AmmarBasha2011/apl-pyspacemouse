Last updated: 2026-12-07

# مكتبة pyspacemouse للغة APL

مكتبة pyspacemouse للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `pyspacemouse`.

## التثبيت

```
عمار مكتبة تحميل pyspacemouse
```

أو من داخل مشروعك:

```apl
استورد pyspacemouse
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `pyspacemouse`، فلازم تكون متسطبة:

```
pip install pyspacemouse
```

## الكلمات اللي بتضيفها

**49 عنصراً عربياً** (الدوال: 41، الثوابت: 8).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `بيسباسيماوس_أنواع_اكسيس_سبيك` | `pyspacemouse.types.AxisSpec` | دالة |
| `بيسباسيماوس_أنواع_اكسيس_كونفينتيون` | `pyspacemouse.types.AxisConvention` | دالة |
| `بيسباسيماوس_أنواع_بوتون_حالة` | `pyspacemouse.types.ButtonState` | دالة |
| `بيسباسيماوس_أنواع_بوتون_سبيك` | `pyspacemouse.types.ButtonSpec` | دالة |
| `بيسباسيماوس_أنواع_ديفيك_معلومات` | `pyspacemouse.types.DeviceInfo` | دالة |
| `بيسباسيماوس_أنواع_ديفيك_معلومات_جلب_بوتون_اسم` | `pyspacemouse.types.DeviceInfo.get_button_name` | دالة |
| `بيسباسيماوس_أنواع_سباك_ماوس_حالة` | `pyspacemouse.types.SpaceMouseState` | دالة |
| `بيسباسيماوس_أنواع_سباك_ماوس_حالة_يملك_موتيون` | `pyspacemouse.types.SpaceMouseState.has_motion` | دالة |
| `بيسباسيماوس_إعداد_هيلبيرس_إنشاء_ديفيك_معلومات` | `pyspacemouse.config_helpers.create_device_info` | دالة |
| `بيسباسيماوس_إعداد_هيلبيرس_ابلي_اكسيس_كونفينتيون` | `pyspacemouse.config_helpers.apply_axis_convention` | دالة |
| `بيسباسيماوس_إعداد_هيلبيرس_موديفي_ديفيك_معلومات` | `pyspacemouse.config_helpers.modify_device_info` | دالة |
| `بيسباسيماوس_ابي_افتح` | `pyspacemouse.api.open` | دالة |
| `بيسباسيماوس_ابي_افتح_حسب_مسار` | `pyspacemouse.api.open_by_path` | دالة |
| `بيسباسيماوس_ابي_افتح_ويث_إعداد` | `pyspacemouse.api.open_with_config` | دالة |
| `بيسباسيماوس_ابي_جلب_سوبورتيد_ديفيسيس` | `pyspacemouse.api.get_supported_devices` | دالة |
| `بيسباسيماوس_ابي_جلب_كل_هيد_ديفيسيس` | `pyspacemouse.api.get_all_hid_devices` | دالة |
| `بيسباسيماوس_ابي_جلب_كونيكتيد_ديفيسيس` | `pyspacemouse.api.get_connected_devices` | دالة |
| `بيسباسيماوس_ابي_جلب_كونيكتيد_ديفيسيس_حسب_مسار` | `pyspacemouse.api.get_connected_devices_by_path` | دالة |
| `بيسباسيماوس_بيسباسيماوس_كلي_برينت_فيرسيون_كلي` | `pyspacemouse.pyspacemouse_cli.print_version_cli` | دالة |
| `بيسباسيماوس_بيسباسيماوس_كلي_تيست_كونيكت_كلي` | `pyspacemouse.pyspacemouse_cli.test_connect_cli` | دالة |
| `بيسباسيماوس_بيسباسيماوس_كلي_قائمة_سباسيماوس_كلي` | `pyspacemouse.pyspacemouse_cli.list_spacemouse_cli` | دالة |
| `بيسباسيماوس_بيسباسيماوس_كلي_قائمة_سوبورتيد_ديفيسيس_كلي` | `pyspacemouse.pyspacemouse_cli.list_supported_devices_cli` | دالة |
| `بيسباسيماوس_بيسباسيماوس_كلي_قائمة_كل_هيد_ديفيسيس_كلي` | `pyspacemouse.pyspacemouse_cli.list_all_hid_devices_cli` | دالة |
| `بيسباسيماوس_بيسباسيماوس_كلي_مين` | `pyspacemouse.pyspacemouse_cli.main` | دالة |
| `بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك` | `pyspacemouse.device.SpaceMouseDevice` | دالة |
| `بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_أغلق` | `pyspacemouse.device.SpaceMouseDevice.close` | دالة |
| `بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_افتح` | `pyspacemouse.device.SpaceMouseDevice.open` | دالة |
| `بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_اقرأ` | `pyspacemouse.device.SpaceMouseDevice.read` | دالة |
| `بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_امسح_كالباكس` | `pyspacemouse.device.SpaceMouseDevice.clear_callbacks` | دالة |
| `بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_جلب_بوتون_اسم` | `pyspacemouse.device.SpaceMouseDevice.get_button_name` | دالة |
| `بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_ديسكريب_كونيكتيون` | `pyspacemouse.device.SpaceMouseDevice.describe_connection` | دالة |
| `بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_ضبط_إعداد` | `pyspacemouse.device.SpaceMouseDevice.set_config` | دالة |
| `بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_ضبط_ليد` | `pyspacemouse.device.SpaceMouseDevice.set_led` | دالة |
| `بيسباسيماوس_ديفيك_سباك_ماوس_ديفيك_كونفيجور` | `pyspacemouse.device.SpaceMouseDevice.configure` | دالة |
| `بيسباسيماوس_كالباكس_إعداد` | `pyspacemouse.callbacks.Config` | دالة |
| `بيسباسيماوس_كالباكس_بوتون_رد_نداء` | `pyspacemouse.callbacks.ButtonCallback` | دالة |
| `بيسباسيماوس_كالباكس_دوف_رد_نداء` | `pyspacemouse.callbacks.DofCallback` | دالة |
| `بيسباسيماوس_لودير_حمّل_ديفيك_سبيكس` | `pyspacemouse.loader.load_device_specs` | دالة |
| `بيسباسيماوس_وتيلس_برينت_بوتونس` | `pyspacemouse.utils.print_buttons` | دالة |
| `بيسباسيماوس_وتيلس_برينت_حالة` | `pyspacemouse.utils.print_state` | دالة |
| `بيسباسيماوس_وتيلس_سيلينت_رد_نداء` | `pyspacemouse.utils.silent_callback` | دالة |
| `بيسباسيماوس_أنواع_اكسيس_كونفينتيون_HID` | `pyspacemouse.types.AxisConvention.HID` | ثابت |
| `بيسباسيماوس_أنواع_اكسيس_كونفينتيون_HID_Z_UP` | `pyspacemouse.types.AxisConvention.HID_Z_UP` | ثابت |
| `بيسباسيماوس_أنواع_اكسيس_كونفينتيون_ROS` | `pyspacemouse.types.AxisConvention.ROS` | ثابت |
| `بيسباسيماوس_أنواع_اكسيس_كونفينتيون_UNITY` | `pyspacemouse.types.AxisConvention.UNITY` | ثابت |
| `بيسباسيماوس_أنواع_اكسيس_كونفينتيون_ليجاسي` | `pyspacemouse.types.AxisConvention.LEGACY` | ثابت |
| `بيسباسيماوس_ديفيك_TYPE_تشيكينج` | `pyspacemouse.device.TYPE_CHECKING` | ثابت |
| `بيسباسيماوس_كالباكس_TYPE_تشيكينج` | `pyspacemouse.callbacks.TYPE_CHECKING` | ثابت |
| `بيسباسيماوس_وتيلس_TYPE_تشيكينج` | `pyspacemouse.utils.TYPE_CHECKING` | ثابت |
