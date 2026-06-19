from app.models import DiagnosisResponse, Game, Resolution

# 予算（万円）の下限とおすすめ構成・GPUの性能スコア（基準=WQHDでの基礎FPS相当）。
# 閾値が低い順に並べておき、予算以下の最後の行を採用することで「予算内で最も高い構成」を選ぶ。
RECOMMENDATION_TABLE: list[tuple[int, str, str, int, int]] = [
    # (閾値, cpu, gpu, price, gpu_score)
    (10, "Ryzen 5 5500", "GTX1650", 100000, 40),
    (15, "Ryzen 5 7500F", "RTX4060", 150000, 75),
    (20, "Ryzen 7 7700", "RTX5070", 200000, 110),
    (30, "Ryzen 7 9700X", "RTX5070Ti", 300000, 140),
    (50, "Ryzen 9 9900X", "RTX5090", 500000, 200),
]

# 解像度による負荷係数（解像度が上がるほど同じGPUでもFPSは下がる）
RESOLUTION_FACTOR: dict[Resolution, float] = {
    Resolution.FHD: 1.5,
    Resolution.WQHD: 1.0,
    Resolution.UHD_4K: 0.55,
}

# ゲームごとの軽さ係数（軽いゲームほど高いFPSが出る）
GAME_FACTOR: dict[Game, float] = {
    Game.APEX: 1.3,
    Game.FF14: 1.1,
    Game.MONSTER_HUNTER_WILDS: 0.7,
}


def _lookup_spec(budget: int) -> tuple[str, str, int, int]:
    matched = RECOMMENDATION_TABLE[0]
    for row in RECOMMENDATION_TABLE:
        threshold = row[0]
        if budget >= threshold:
            matched = row
        else:
            break
    _, cpu, gpu, price, gpu_score = matched
    return cpu, gpu, price, gpu_score


def diagnose(budget: int, game: Game, resolution: Resolution) -> DiagnosisResponse:
    cpu, gpu, price, gpu_score = _lookup_spec(budget)
    expected_fps = round(gpu_score * RESOLUTION_FACTOR[resolution] * GAME_FACTOR[game])
    return DiagnosisResponse(cpu=cpu, gpu=gpu, price=price, expected_fps=expected_fps)
