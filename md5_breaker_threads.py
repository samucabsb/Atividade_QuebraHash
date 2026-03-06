import hashlib
import threading
import time

TARGET_HASH = "ca6ae33116b93e57b87810a27296fc36"
MAX_NUMBER = 1_000_000_000  # 9 dígitos

found = False
result = None

counter = 0
counter_lock = threading.Lock()

PRINT_INTERVAL = 5_000_000  # atualiza progresso a cada 5M hashes


def worker(start, end):
    global found, result, counter

    local_count = 0

    for i in range(start, end):

        if found:
            return

        candidate = f"{i:09d}"
        md5 = hashlib.md5(candidate.encode()).hexdigest()

        if md5 == TARGET_HASH:
            result = candidate
            found = True
            return

        local_count += 1

        if local_count >= PRINT_INTERVAL:
            with counter_lock:
                counter += local_count
                local_count = 0


def monitor(start_time):
    global counter

    while not found:
        time.sleep(2)

        with counter_lock:
            checked = counter

        elapsed = time.time() - start_time

        if elapsed > 0:
            rate = checked / elapsed
        else:
            rate = 0

        percent = (checked / MAX_NUMBER) * 100

        print(
            f"Progresso: {checked:,} hashes | "
            f"{percent:.4f}% | "
            f"{rate:,.0f} hashes/s"
        )


def main():
    global found

    threads_count = int(input("Quantas threads deseja usar? "))

    chunk = MAX_NUMBER // threads_count

    threads = []

    start_time = time.time()

    monitor_thread = threading.Thread(target=monitor, args=(start_time,), daemon=True)
    monitor_thread.start()

    for t in range(threads_count):

        start = t * chunk
        end = (t + 1) * chunk if t != threads_count - 1 else MAX_NUMBER

        thread = threading.Thread(target=worker, args=(start, end))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    elapsed = time.time() - start_time

    if result:
        print(f"\nSenha encontrada: {result}")
    else:
        print("\nSenha não encontrada")

    print(f"Tempo total: {elapsed:.2f} segundos")


if __name__ == "__main__":
    main()