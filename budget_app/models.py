# budget_app/models.py

# dataclass: 데이터를 담는 클래스를 간결하게 만들어주는 데코레이터
# field: 기본값 설정 시 사용 (리스트/딕셔너리 기본값에 필요)
from dataclasses import dataclass, field


@dataclass
class Transaction:
    """거래 1건을 표현하는 데이터 클래스"""
    id: str                              # 유일한 식별자 (예: TX-000001)
    type: str                            # "income" 또는 "expense"
    date: str                            # "YYYY-MM-DD" 형식
    amount: int                          # 양수 정수
    category: str                        # 등록된 카테고리명
    memo: str = ""                       # 선택 입력, 기본값 빈 문자열
    tags: list[str] = field(default_factory=list)  # 선택 입력, 기본값 빈 리스트

    def to_dict(self) -> dict:
        """파일에 저장하기 위해 딕셔너리로 변환"""
        return {
            "id": self.id,
            "type": self.type,
            "date": self.date,
            "amount": self.amount,
            "category": self.category,
            "memo": self.memo,
            "tags": self.tags,  # 리스트 그대로 저장 (JSONL이므로 OK)
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Transaction":
        """파일에서 읽은 딕셔너리를 Transaction 객체로 변환"""
        return cls(
            id=data["id"],
            type=data["type"],
            date=data["date"],
            amount=int(data["amount"]),      # 파일에서 읽으면 문자열일 수 있으므로 변환
            category=data["category"],
            memo=data.get("memo", ""),       # 없으면 기본값 ""
            tags=data.get("tags", []),       # 없으면 기본값 []
        )


@dataclass
class Category:
    """카테고리 1개를 표현하는 데이터 클래스"""
    name: str  # 카테고리 이름 (예: "food", "transport")

    def to_dict(self) -> dict:
        return {"name": self.name}

    @classmethod
    def from_dict(cls, data: dict) -> "Category":
        return cls(name=data["name"])


@dataclass
class Budget:
    """월 예산 1건을 표현하는 데이터 클래스"""
    month: str    # "YYYY-MM" 형식 (예: "2024-01")
    amount: int   # 예산 금액 (양수)

    def to_dict(self) -> dict:
        return {
            "month": self.month,
            "amount": self.amount,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Budget":
        return cls(
            month=data["month"],
            amount=int(data["amount"]),
        )