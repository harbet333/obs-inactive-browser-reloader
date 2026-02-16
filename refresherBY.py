#https://github.com/harbet333

import obspython as obs
import time

# -----------------------------
# Настройки
browser_source_name = ""
check_interval_sec = 5         # Интервал проверки (секунды)
silence_timeout_sec = 10       # Время ожидания перед обновлением (секунды)
start_timerrrs = 9999
last_sound_time = 0
source = None

# -----------------------------
# Функция для принудительного обновления браузера без кэша
def refresh_browser_no_cache(source):
    obs.script_log(obs.LOG_INFO, "7")
    props = obs.obs_source_properties(source)

    if not props:
        obs.script_log(obs.LOG_INFO, "Не удалось получить свойства источника.")
        return False

    # Попытка найти кнопку "refreshnocache" (обновить без кэша)
    prop = obs.obs_properties_get(props, "refreshnocache")
    if not prop:
        # Если не найдена, пробуем обычное обновление "refresh"
        prop = obs.obs_properties_get(props, "refresh")

    if prop:
        obs.script_log(obs.LOG_INFO, "Кнопка обновления найдена. Выполняется обновление...")
        obs.obs_property_button_clicked(prop, source)
        obs.obs_properties_destroy(props)
        return True
    else:
        obs.obs_properties_destroy(props)
        obs.script_log(obs.LOG_INFO, "Кнопка обновления для этого источника не найдена.")
        return False

# -----------------------------
# Основная функция проверки
def check_audio_and_reload():
    
    obs.script_log(obs.LOG_INFO, "6")
    global last_sound_time, source, start_timerrrs
    if time.time() - start_timerrrs > 10 :
        source_name = browser_source_name
        silence_timeout = silence_timeout_sec

        if not source_name:
            return

        source = obs.obs_get_source_by_name(source_name)
        if not source:
            obs.script_log(obs.LOG_INFO, f"Источник '{source_name}' не найден.")
            return

        audio_active = obs.obs_source_audio_pending(source)

        if not audio_active:
            obs.script_log(obs.LOG_INFO, "Аудиосигнал присутствует")
            last_sound_time = time.time()
        else:
            obs.script_log(obs.LOG_INFO, "Аудиосигнал отсутствует")
            if time.time() - last_sound_time > silence_timeout:
                obs.script_log(obs.LOG_INFO, "Обновление источника без кэша...")

                # Полное обновление браузера
                success = refresh_browser_no_cache(source)
                if success:
                    last_sound_time = time.time()
                else:
                    obs.script_log(obs.LOG_INFO, "Не удалось обновить источник.")

        obs.obs_source_release(source)

# -----------------------------
# Интерфейс OBS
def script_description():
    obs.script_log(obs.LOG_INFO, "5")
    return "Проверяет наличие аудиопотока в источнике браузера. Если звук отсутствует в течение заданного времени, страница обновляется без использования кэша."

def script_update(settings):

    obs.script_log(obs.LOG_INFO, "4")
    global browser_source_name, check_interval_sec, silence_timeout_sec, last_sound_time, start_timerrrs
    start_timerrrs = time.time()
    browser_source_name = obs.obs_data_get_string(settings, "browser_source_name")
    check_interval_sec = obs.obs_data_get_int(settings, "check_interval_sec")
    silence_timeout_sec = obs.obs_data_get_int(settings, "silence_timeout_sec")

    # Инициализация времени последнего звука текущим временем
    last_sound_time = time.time()

    obs.timer_remove(check_audio_and_reload)
    obs.timer_add(check_audio_and_reload, check_interval_sec * 1000)

def script_properties():
    obs.script_log(obs.LOG_INFO, "3")
    props = obs.obs_properties_create()

    list_prop = obs.obs_properties_add_list(
        props,
        "browser_source_name",
        "Источник браузера",
        obs.OBS_COMBO_TYPE_EDITABLE,
        obs.OBS_COMBO_FORMAT_STRING
    )

    sources = obs.obs_enum_sources()
    if sources:
        for source in sources:
            source_id = obs.obs_source_get_unversioned_id(source)
            if source_id == "browser_source":
                name = obs.obs_source_get_name(source)
                obs.obs_property_list_add_string(list_prop, name, name)
        obs.source_list_release(sources)

    obs.obs_properties_add_int(props, "check_interval_sec", "Интервал проверки (сек)", 1, 60, 1)
    obs.obs_properties_add_int(props, "silence_timeout_sec", "Тайм-аут тишины (сек)", 1, 3000, 1)

    return props

def script_load(settings):
    obs.script_log(obs.LOG_INFO, "1")
    # Таймер устанавливается в script_update
    pass

def script_defaults(settings):
    obs.obs_data_set_default_int(settings, "check_interval_sec", 1)
    obs.obs_data_set_default_int(settings, "silence_timeout_sec", 300)

def script_unload():
    obs.script_log(obs.LOG_INFO, "2")

    obs.timer_remove(check_audio_and_reload)
