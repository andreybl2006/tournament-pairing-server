from app.pairings import generate_round_robin

def test_even_teams_each_pair_meets_once():
    # Берем 4 футбольные команды
    teams = ["Спартак", "Зенит", "Динамо", "ЦСКА"]
    rounds = generate_round_robin(teams)
    
    assert len(rounds) == 3  # n-1 туров
    
    all_pairs = set()
    for round_pairs in rounds:
        for p1, p2 in round_pairs:
            pair = frozenset([p1, p2])
            assert pair not in all_pairs, f"Пара {pair} повторилась!"
            all_pairs.add(pair)
    
    assert len(all_pairs) == 6  # всего 6 уникальных пар

def test_odd_teams_has_bye():
    # 5 команд — кто-то должен отдыхать в каждом туре
    teams = ["Спартак", "Зенит", "Динамо", "ЦСКА", "Локомотив"]
    rounds = generate_round_robin(teams)
    
    assert len(rounds) == 5
    
    for round_pairs in rounds:
        # Считаем, сколько пар играют с None (отдыхающий)
        none_count = sum(1 for p1, p2 in round_pairs if p1 is None or p2 is None)
        assert none_count == 1