"""屏幕分辨率和主操作点，供运行脚本与只读预检共用。"""
from __future__ import annotations

EXPECTED_SCREEN_SIZE = (1440, 3200)
MAIN_ACTION_POINT = (1119, 3088)

# 华为 BRA-AL00 的三键导航占用屏幕底部 130 像素。主操作点取自实测票档按钮中心。
MAIN_ACTION_POINTS = {
    EXPECTED_SCREEN_SIZE: MAIN_ACTION_POINT,
    (1216, 2688): (946, 2460),
}


def resolve_main_action_point(screen_size: tuple[int, int]) -> tuple[int, int]:
    point = MAIN_ACTION_POINTS.get(screen_size)
    if point is None:
        supported = "、".join(f"{width}×{height}" for width, height in MAIN_ACTION_POINTS)
        raise RuntimeError(
            f"手机分辨率为 {screen_size[0]}×{screen_size[1]}，已配置分辨率为 {supported}。"
            "K80 请在 设置 → 显示与亮度 → 屏幕分辨率 中选择 WQHD+"
        )
    return point
