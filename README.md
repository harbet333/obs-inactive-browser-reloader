# inactive-browser-source-reloader

auto refresh browser source if there has been no audio stream for a specified amount of time

# (BY)
**НАСТОЯТЕЛЬНО РЕКОМЕНДУЮ ИСПОЛЬЗОВАТЬ ВЕРСИЮ OBS 32.0.2**

Скрипт для **OBS 32.0.2** на Python, который автоматически перезагружает источник "Браузер", если в нём пропадает звук. Делался специально для донатных сервисов, которые любят "отваливаться"

Python 3.10
---

### Основные функции
* **Авто-детектор тишины:** Скрипт анализирует аудио-активность источника в реальном времени
* **Работает даже если звук в микшере выключен, главное чтоб в условном донате он был**.
* **Hard Refresh:** Использует функцию `refreshnocache` для полной очистки кэша при перезагрузке.
* **Защита при старте:** Имеет встроенную задержку (10 сек), чтобы не перезагружать страницу, пока она еще грузится после запуска OBS.
* **Логирование:** Выводит статус работы в "Журнал скриптов" OBS для удобной отладки.

---

### Настройки
В интерфейсе скрипта доступны следующие параметры:

| Параметр | Описание |
| :--- | :--- |
| **Источник браузера** | Выберите из списка нужный Browser Source. |
| **Интервал проверки** | Как часто (в сек.) скрипт проверяет наличие звука. |
| **Тайм-аут тишины** | Через сколько секунд тишины выполнить перезагрузку. |

---

### Установка и запуск
0. **ВАЖНО, В СВОЙСТВАХ ИСТОЧНИКА ДОЛЖНА СТОЯТЬ ГАЛКА"УПРАВЛЕНИЕ АУДИО ЧЕРЕЗ ОБС"**
1. **Скачайте файл:** Сохраните код как `refresherBY.py`.
2. **Добавьте в OBS:** * Перейдите в `Инструменты` -> `Скрипты`.
   * Нажмите `+` и выберите ваш файл.
3. **Настройте Python:** * Убедитесь, что во вкладке "Настройки Python" указан путь к установленной версии Python (обычно 3.10 или выше).
4. **Выберите источник:** В настройках скрипта выберите ваш браузерный источник и задайте время (например, проверка каждые 5 сек, тайм-аут 10 сек).

**ОДИН ИСТОЧНИК - ОДИН СКРИПТ. ПРОСТО ДОБАВЬТЕ СТОЛЬКО КОПИЙ СКРИПТА, СКОЛЬКО ВАМ НУЖНО**
---

### Логика работы (для разработчиков)
Скрипт работает по следующему алгоритму:
1. Вызывает `obs_source_audio_pending(source)` для проверки активности звука.
2. Если звук есть — обновляет метку времени `last_sound_time`.
3. Если звука нет дольше чем `silence_timeout_sec` — ищет свойство кнопки `refreshnocache` и программно нажимает её через `obs_property_button_clicked`.

---



# (EN)

**STRONGLY RECOMMENDED TO USE OBS VERSION 32.0.2**

A Python script for **OBS 32.0.2** that automatically reloads a "Browser" source if its audio disappears. Specifically designed for donation alerts and widgets that tend to "freeze" or lose connection.

Python 3.10
---

### Key Features
* **Auto Silence Detector:** The script analyzes the source's audio activity in real-time.
* **Independent of Mixer:** Works even if the source is muted in the OBS mixer, as long as the source itself (e.g., donation widget) is generating audio signals.
* **Hard Refresh:** Utilizes the `refreshnocache` function to completely clear the cache during a reload.
* **Startup Protection:** Features a built-in 10-second delay to prevent reloading while the page is still initialising after OBS starts.
* **Logging:** Displays operational status in the OBS "Script Log" for easy debugging.

---

### Settings
The following parameters are available in the script interface:

| Parameter | Description |
| :--- | :--- |
| **Browser Source** | Select the target Browser Source from the list. |
| **Check Interval** | How often (in seconds) the script checks for audio. |
| **Silence Timeout** | How many seconds of silence should pass before triggering a reload. |

---

### Installation and Setup
0. **IMPORTANT: For the script to function correctly, the "Control audio via OBS" option must be checked in the properties of your Browser Source.**
1. **Download the file:** Save the code as `refresherEN.py`.
2. **Add to OBS:** * Go to `Tools` -> `Scripts`.
   * Click the `+` button and select your file.
3. **Configure Python:** * Ensure that the "Python Settings" tab points to your installed Python path (usually 3.10 or higher).
4. **Select Source:** In the script settings, choose your browser source and set the timing (e.g., check every 5 sec, timeout 10 sec).

**ONE SOURCE - ONE SCRIPT. Simply add as many copies of the script as you need for multiple sources.**

---

### Logic (For Developers)
The script follows this algorithm:
1. Calls `obs_source_audio_pending(source)` to check for audio activity.
2. If audio is detected — updates the `last_sound_time` timestamp.
3. If silence persists longer than `silence_timeout_sec` — looks for the `refreshnocache` button property and programmatically triggers it via `obs_property_button_clicked`.

---
