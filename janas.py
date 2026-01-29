from typing import List, Dict, Tuple

# TODO: Implement each function below.

def calculate_statistics(data: List[float]) -> Dict[str, float]:
     mean=sum(data)/len(data)
     std=(sum((x- mean)**2 for x in data)/len(data)) **0.5
     return {"mean":mean,"min":min(data), "max":max(data), "std":std}


def normalize_data(data: List[float], method: str = "minmax") -> List[float]:
    if method=="minmax":
        mn,mx=min(data),max(data)
        return [(x-mn) /(mx -mn) for x in data]
    stats =calculate_statistics(data)
    return[(x-stats["mean"])/stats["std"] for x in data]


def remove_outliers(data: List[float], threshold: float) -> List[float]:
    stats=calculate_statistics(data)
    return[x for x in data if abs((x-stats["mean"])/stats["std"])<=threshold]

def train_test_split(data: List[float], ratio: float = 0.8) -> Tuple[List[float], List[float]]:
    split=int(len(data)* ratio)
    return data[:split],data[split:]


def encode_labels(labels: List[str]) -> Dict[str, int]:
    return{label:i for i,label in enumerate(set(labels))}

# TODO: Add small tests for each function.
data = [10, 20, 30, 40, 50]
labels = ["cat", "dog", "cat"]

print(calculate_statistics(data))
print(normalize_data(data))
print(remove_outliers(data + [1000], 2))
print(train_test_split(data))
print(encode_labels(labels))