import requests, json, os

if __name__ == '__main__':
    sckey = os.environ.get("PUSHPLUS_TOKEN", "")
    sendContent = ''
    cookies = [c for c in os.environ.get("GLADOS_COOKIE", "").split("&") if c]
    if not cookies:
        print('未获取到COOKIE变量')
        exit(0)

    url = "https://glados.rocks/api/user/checkin"
    url2 = "https://glados.rocks/api/user/status"
    referer = 'https://glados.rocks/console/checkin'
    origin = "https://glados.rocks"
    useragent = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/102.0.0.0 Safari/537.36"
    payload = {'token': 'glados.one'}
    email = ''

    for cookie in cookies:
        headers = {
            'cookie': cookie,
            'referer': referer,
            'origin': origin,
            'user-agent': useragent,
        }
        checkin = requests.post(
            url,
            headers={**headers, 'content-type': 'application/json;charset=UTF-8'},
            data=json.dumps(payload),
        )
        state = requests.get(url2, headers=headers)
        state_json = state.json()
        if 'data' not in state_json or 'message' not in checkin.text:
            print('cookie已失效')
            if sckey:
                requests.get('http://www.pushplus.plus/send?token=' + sckey + '&title=GLaDOS签到失败&content=cookie已失效')
            continue

        time = state_json['data']['leftDays'].split('.')[0]
        email = state_json['data']['email']
        mess = checkin.json()['message']
        print(f'{email}----结果--{mess}----剩余({time})天')
        sendContent += f'{email}----{mess}----剩余({time})天\n'

    if sckey and sendContent:
        requests.get('http://www.pushplus.plus/send?token=' + sckey + '&title=' + email + '签到成功&content=' + sendContent)
