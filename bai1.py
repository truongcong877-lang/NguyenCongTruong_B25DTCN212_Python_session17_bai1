raw_logs = []
processed_logs = []

def clear_logs():
    global raw_logs

    print('\n--- NẠP DỮ LIỆU LOG ---')
    log_input = input('Nhập chuỗi log thô (cách nhau bởi dấu ;): ')
    table = str.maketrans('', '', '!@#$')
    log_output = log_input.translate(table)
    raw_logs = [log.strip() for log in log_output.split(';')]
    print(f'Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống')


def filter_logs():
    global processed_logs

    if not raw_logs:
        print('Chưa có dữ liệu log, vui lòng thực hiện chức năng 1')
        return

    processed_logs = [
        log for log in raw_logs if 'error' in log.lower() or 'critical' in log.lower()]

    if processed_logs:
        print(f'\nTìm thấy {len(processed_logs)} cảnh báo nguy hiểm:')
        for log in processed_logs:
            print('-', log)
    else:
        print('Không tìm thấy cảnh báo nguy hiểm nào')


def mask_ip():
    if not raw_logs:
        print('Chưa có dữ liệu log, vui lòng thực hiện chức năng 1')
        return
    if not processed_logs:
        print('Chưa có log nguy hiểm để mã hóa')
        return

    masked_logs = []
    for log in processed_logs:
        words = log.split()
        for i in range(len(words)):
            if '.' in words[i]:
                parts = words[i].split('.')
                if len(parts) == 4:
                    parts[2] = '*'
                    parts[3] = '*'
                    words[i] = '.'.join(parts)
        masked_logs.append(' '.join(words))

    print('\n--- MÃ HÓA IP ---')
    print('Báo cáo log an toàn:')

    for index, log in enumerate(masked_logs, start=1):
        print(f'{index}. {log}')

    return masked_logs


while True:

    choice = input('''
============= SECURITY LOG ANALYZER =============
1. Nhập và làm sạch dữ liệu Log thô
2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)
3. Mã hóa địa chỉ IP (Masking)
4. Đóng hệ thống
=================================================
Chọn chức năng (1-4): ''')

    match choice:

        case '1':
            clear_logs()

        case '2':
            filter_logs()

        case '3':
            mask_ip()

        case '4':
            print('Đóng chương trình')
            break

        case _:
            print('Lựa chọn không hợp lệ')