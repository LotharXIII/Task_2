def log_response(response):
    try:
        json_data = response.json()
    except ValueError:
        json_data = None

    request_body = response.request.body
    if request_body:
        try:
            request_body = request_body.decode('utf-8')
        except AttributeError:
            pass

    log = f"""
    REQUEST:
        URL: {response.request.url}
        METHOD: {response.request.method}
    """

    # Проверяем наличие header - Authorization и выводим его, если есть
    headers = getattr(response.request, 'headers', None)
    if headers and 'Authorization' in headers:
        auth_header = headers['Authorization']
        log += f"    HEADERS.AUTHORIZATION: {auth_header}\n"

    # Для POST и PATCH запроса выведем тело запроса
    if response.request.method.upper() in ['POST', 'PATCH'] and request_body:
        log += f"    JSON: {request_body}\n"

    log += f"""
    RESPONSE:
        STATUS_CODE: {response.status_code}
        CONTENT: {response.content}
        JSON: {json_data}
    """
    print(log)