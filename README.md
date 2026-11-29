# Singleton Pattern

## 1. 실습 목적

Singleton 패턴을 구현하고 여러 참조가 하나의 인스턴스를 공유하는지 확인합니다.

## 2. 사용 언어 및 실행 환경

- 사용 언어: Python
- Python 버전: 3.10.6
- 운영체제: Windows
- 개발 환경: Visual Studio Code

## 3. 실행 방법

```bash
py singleton.py
```

## 4. 실행 결과

```text
동일한 인스턴스: True
s1의 count: 10
s2의 count: 10
```

## 5. Singleton 패턴 구현 설명

Singleton 클래스의 클래스 변수인 `_instance`에 생성된 인스턴스를 보관합니다.
`__new__()` 메서드에서 `_instance`가 `None`일 때만 새로운 객체를 생성하도록 구현하였습니다. 반복 요청 시에는 이미 인스턴스가 저장되어 있어 `if` 조건문이 거짓이 되므로 새로운 객체를 생성하지 않고 기존 인스턴스를 반환합니다.
`is` 연산자의 결과가 `True`이고, `s1`에서 변경한 `count` 값이 `s2`에서도 동일하게 출력되므로 두 변수가 하나의 인스턴스를 공유한다는 것을 확인하였습니다.
```
