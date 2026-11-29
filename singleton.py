
class Singleton:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.count = 0

        return cls._instance


s1 = Singleton()
s2 = Singleton()

# 동일한 인스턴스인지 확인
print("동일한 인스턴스:", s1 is s2)

# 첫 번째 변수로 상태 변경
s1.count = 10

# 상태 공유 확인
print("s1의 count:", s1.count)
print("s2의 count:", s2.count)
