from typing import List, Optional, Tuple

def generate_round_robin(teams: List[str]) -> List[List[Tuple[Optional[str], Optional[str]]]]:
    if not teams:
        return []
    participants: List[Optional[str]] = list(teams)
    if len(participants) % 2 == 1:
        participants.append(None)
    n = len(participants)
    rounds = []
    fixed = participants[0]
    rotating = participants[1:]
    for _ in range(n - 1):
        round_pairs = [(fixed, rotating[0])]
        for i in range(1, n // 2):
            round_pairs.append((rotating[i], rotating[-i]))
        rounds.append(round_pairs)
        rotating = [rotating[-1]] + rotating[:-1]
    return rounds