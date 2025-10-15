## Multithreading vs Multiprocessing — Tasks Overview

This repository contains small example tasks demonstrating concurrency in Python.

---

### UA / Українська

#### Task 1 — Завантаження файлів (`task_1_downloading_files_from_network.py`)
- **Що робить**: паралельно завантажує кілька файлів з мережі за списком URL.
- **Використовує**: `threading` і `requests`.
- **Результат**: файли зберігаються в папці `downloads/`.
- **Приклад**:
  ```powershell
  python task_1_downloading_files_from_network.py https://example.com/file1.png https://example.com/file2.pdf
  ```

#### Task 2 — Паралельна обробка зображень (`task_2_parallel_image_processing.py`)
- **Що робить**: обробляє зображення паралельно (resize, grayscale, rotate, blur, thumbnail).
- **Використовує**: `concurrent.futures` і `Pillow` (PIL).
- **Параметри**: `--input`, `--output`, `--mode` (process|thread), `--workers`, `--op`, `--size`.
- **Приклад**:
  ```powershell
  python task_2_parallel_image_processing.py --input sample_images --output out --mode process --op resize --size 200 200
  ```

#### Task 3 — Підрахунок суми чисел у великому масиві (`task_3_summing_numbers_in_large_array.py`)
- **Що робить**: ділить великий масив на `--chunks` частин і паралельно обчислює суму кожної частини у різних процесах (multiprocessing).
- **Опції**: `--size`, `--chunks`, `--seed`.
- **Приклад**:
  ```powershell
  python task_3_summing_numbers_in_large_array.py --size 1000000 --chunks 8
  ```

#### Task 4 — Простий веб-сервер для обслуговування кількох клієнтів (`task_4_creating_web_server_for_multiple_clients.py`)
- **Що робить**: запускає HTTP-сервер, який може одночасно обслуговувати кількох клієнтів за допомогою потоків (ThreadingHTTPServer). Повертає простий текстовий відповідь із повідомленням, шляхом та часом.
- **Опції**: `--port`, `--message`, `--mode` (thread|process), `--max-requests`.
- **Приклад запуску**:
  ```powershell
  python task_4_creating_web_server_for_multiple_clients.py --port 8002 --message "Hi" --max-requests 1
  ```

#### Task 5 — Паралельне шифрування файлів (`task_5_parallel_file_encryption.py`)
- **Що робить**: шифрує файли вказаної папки паралельно.
- **Використовує**: `multiprocessing` і `cryptography`.
- **Параметри**: `--input`, `--output`, `--key`, `--mode` (process|thread), `--workers`.
- **Приклад**:
  ```powershell
  python task_5_parallel_file_encryption.py --input data --output encrypted --key secretkey --mode process --workers 4
  ```

#### Task 6 — Паралельний пошук у текстових файлах (`task_6_parallel_text_search.py`)
- **Що робить**: виконує пошук заданого тексту у файлах паралельно.
- **Використовує**: `concurrent.futures` і `os`.
- **Параметри**: `--input`, `--pattern`, `--mode` (process|thread), `--workers`.
- **Приклад**:
  ```powershell
  python task_6_parallel_text_search.py --input logs --pattern "ERROR" --mode thread --workers 8
  ```

#### Task 7 — Паралельна обробка даних із сенсорів (`task_7_parallel_sensor_data_processing.py`)
- **Що робить**: обробляє дані з кількох сенсорів у реальному часі.
- **Використовує**: `asyncio` і `queue`.
- **Параметри**: `--sensors`, `--interval`, `--duration`.
- **Приклад**:
  ```powershell
  python task_7_parallel_sensor_data_processing.py --sensors 5 --interval 1 --duration 60
  ```

---

### EN / English

#### Task 1 — Downloading files (`task_1_downloading_files_from_network.py`)
- **What it does**: downloads multiple files concurrently from provided URLs.
- **Uses**: `threading` and `requests`.
- **Output**: saved files in the `downloads/` folder.
- **Example**:
  ```powershell
  python task_1_downloading_files_from_network.py https://example.com/file1.png https://example.com/file2.pdf
  ```

#### Task 2 — Parallel image processing (`task_2_parallel_image_processing.py`)
- **What it does**: processes images in parallel (resize, grayscale, rotate, blur, thumbnail).
- **Uses**: `concurrent.futures` and `Pillow` (PIL).
- **Options**: `--input`, `--output`, `--mode` (process|thread), `--workers`, `--op`, `--size`.
- **Example**:
  ```powershell
  python task_2_parallel_image_processing.py --input sample_images --output out --mode process --op resize --size 200 200
  ```

#### Task 3 — Summing numbers in a large array (`task_3_summing_numbers_in_large_array.py`)
- **What it does**: splits a large array into `--chunks` parts and computes the sum of each part in parallel using multiprocessing.
- **Options**: `--size`, `--chunks`, `--seed`.
- **Example**:
  ```powershell
  python task_3_summing_numbers_in_large_array.py --size 1000000 --chunks 8
  ```

#### Task 4 — Simple web server for multiple clients (`task_4_creating_web_server_for_multiple_clients.py`)
- **What it does**: runs an HTTP server capable of serving multiple clients concurrently using threads (ThreadingHTTPServer). Returns a plain-text response with a message, path and time.
- **Options**: `--port`, `--message`, `--mode` (thread|process), `--max-requests`.
- **Example**:
  ```powershell
  python task_4_creating_web_server_for_multiple_clients.py --port 8002 --message "Hi" --max-requests 1
  ```

#### Task 5 — Parallel file encryption (`task_5_parallel_file_encryption.py`)
- **What it does**: encrypts files in the specified folder in parallel.
- **Uses**: `multiprocessing` and `cryptography`.
- **Options**: `--input`, `--output`, `--key`, `--mode` (process|thread), `--workers`.
- **Example**:
  ```powershell
  python task_5_parallel_file_encryption.py --input data --output encrypted --key secretkey --mode process --workers 4
  ```

#### Task 6 — Parallel text search in files (`task_6_parallel_text_search.py`)
- **What it does**: performs a search for the specified text in files in parallel.
- **Uses**: `concurrent.futures` and `os`.
- **Options**: `--input`, `--pattern`, `--mode` (process|thread), `--workers`.
- **Example**:
  ```powershell
  python task_6_parallel_text_search.py --input logs --pattern "ERROR" --mode thread --workers 8
  ```

#### Task 7 — Parallel sensor data processing (`task_7_parallel_sensor_data_processing.py`)
- **What it does**: processes data from multiple sensors in real-time.
- **Uses**: `asyncio` and `queue`.
- **Options**: `--sensors`, `--interval`, `--duration`.
- **Example**:
  ```powershell
  python task_7_parallel_sensor_data_processing.py --sensors 5 --interval 1 --duration 60
  ```

---

### Notes
- To install dependencies:
  ```powershell
  pip install -r requirements.txt
  ```

