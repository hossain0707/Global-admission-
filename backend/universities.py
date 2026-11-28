UNIVERSITIES = [
{"name":"Pukyong National University","city":"Busan","url":"https://www.pknu.ac.kr/"},
{"name":"Pusan National University","city":"Busan","url":"https://www.pusan.ac.kr/"},
{"name":"Seoul National University","city":"Seoul","url":"https://www.snu.ac.kr/"},
{"name":"KAIST","city":"Daejeon","url":"https://www.kaist.ac.kr/"},
{"name":"Yonsei University","city":"Seoul","url":"https://www.yonsei.ac.kr/"},
{"name":"Inha University","city":"Incheon","url":"https://www.inha.ac.kr/"}]
def search(city=""):
    return [dict(u, tuition=None, scholarship=None, eligibility="Needs confirmation", verified=False) for u in UNIVERSITIES if not city or u["city"].casefold()==city.casefold()]
