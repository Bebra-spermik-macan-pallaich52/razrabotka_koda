import json
from services.agreements import Agreements


if __name__ == "__main__":
    api = Agreements()
    print(json.dumps(api.watch_agreements(), ensure_ascii=False, indent=2))
