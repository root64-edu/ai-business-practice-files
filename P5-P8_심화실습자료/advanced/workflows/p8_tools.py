"""Validate and inspect independently sourced tourism points; no routing or network."""
import json, math

def checked_places(data):
    if not isinstance(data, dict):
        raise ValueError('관광지 자료는 객체여야 합니다.')
    places = data['places']
    if not isinstance(places, list) or not places:
        raise ValueError('관광지 목록이 비어 있거나 목록 형식이 아닙니다.')
    found = {}
    for p in places:
        if not isinstance(p, dict):
            raise ValueError('각 관광지 자료는 객체여야 합니다.')
        for name in ('id', 'name', 'content_id', 'address', 'source', 'retrieved_at'):
            if not isinstance(p.get(name), str) or not p[name].strip():
                raise ValueError('관광지 필수 문자열 누락: '+name)
        if p['id'] in found:
            raise ValueError('관광지 ID 중복')
        for name, low, high in [('longitude', -180, 180), ('latitude', -90, 90)]:
            value = p.get(name)
            if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value) or not low <= value <= high:
                raise ValueError('좌표 형식 또는 범위 오류: '+name)
        if not 124 <= p['longitude'] <= 132 or not 33 <= p['latitude'] <= 39:
            raise ValueError('이번 국내 관광지 자료의 좌표 범위를 벗어났습니다.')
        found[p['id']] = p
    return found

def main(action_json: str, data_json: str) -> dict:
    try:
        action, data = json.loads(action_json), json.loads(data_json)
        found = checked_places(data)
        if not isinstance(action, dict) or set(action) != {'tool', 'arguments'}:
            raise ValueError('행동에는 tool과 arguments만 씁니다.')
        args = action['arguments']
        if not isinstance(args, dict):
            raise ValueError('arguments는 객체여야 합니다.')
        if action['tool'] == 'inspect_place':
            if set(args) != {'place_id'} or not isinstance(args['place_id'], str):
                raise ValueError('inspect_place에는 place_id 문자열 하나가 필요합니다.')
            ids = [args['place_id']]
        elif action['tool'] == 'compare_places':
            if set(args) != {'place_ids'}:
                raise ValueError('compare_places에는 place_ids만 씁니다.')
            ids = args['place_ids']
            if not isinstance(ids, list) or not 2 <= len(ids) <= 4 or not all(isinstance(x, str) for x in ids) or len(set(ids)) != len(ids):
                raise ValueError('비교 대상은 서로 다른 관광지 ID 2~4개입니다.')
        else:
            raise ValueError('허용되지 않은 도구')
        if any(id not in found for id in ids):
            raise ValueError('자료에 없는 관광지 ID')
        items = [{k: found[id][k] for k in ('id', 'name', 'content_id', 'address', 'longitude', 'latitude', 'source', 'retrieved_at')} for id in ids]
        observation = {'tool': action['tool'], 'places': items, 'count': len(items),
            'checks_not_completed': ['방문일의 운영시간·휴관·요금', '출입구·주차장·휠체어 접근성', '실제 이동수단·이동시간'],
            'scope': '관광지 기본 정보와 대표점 좌표만 대조합니다. 길찾기·예약·방문 가능 여부는 판단하지 않습니다.'}
        return {'status': '도구 실행 완료', 'observation': json.dumps(observation, ensure_ascii=False)}
    except (ValueError, KeyError, TypeError) as e:
        return {'status': '도구 입력 확인 필요', 'observation': json.dumps({'error': str(e)}, ensure_ascii=False)}
