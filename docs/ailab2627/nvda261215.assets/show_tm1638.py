#!/usr/bin/env python3
"""Standalone TM1638 showcase/test tool (LED / 7-segment).

This file is extracted from the old ``jeston_ai`` project and now lives in the
self-contained ``app10`` directory.  You can use it to show/test the TM1638 board
without importing ``assistant`` or any other part of the demo:

  * low-level bit-banging:  rpi_TM1638/TM1638s.py
  * LED / segment:          rpi_TM1638/TMBoards.py
  * 7-segment font:         rpi_TM1638/Font.py

The original driver and font come from the ``rpi_TM1638`` project.  The
protocol constants and font are kept for compatibility.

Wiring (Jetson 40-pin header):

    TM1638 VCC -> pin 1  (3.3V)
    TM1638 GND -> pin 6  (GND)
    TM1638 STB -> pin 11 (GPIO17 / BCM 17)
    TM1638 CLK -> pin 13 (GPIO27 / BCM 27)
    TM1638 DIO -> pin 15 (GPIO22 / BCM 22)

The code uses BCM numbers (17/27/22), which are the defaults below.

Usage on a Jetson (real hardware):

    python show_tm1638.py demo
    python show_tm1638.py led on 1 3
    python show_tm1638.py led off 2
    python show_tm1638.py led all
    python show_tm1638.py led clear
    python show_tm1638.py text HELLO
    python show_tm1638.py clear
    python show_tm1638.py menu
    python show_tm1638.py --wiring
    python show_tm1638.py --check
    python show_tm1638.py --selftest

On a computer without ``Jetson.GPIO`` the script automatically uses a simple
simulation.  You can also force it with ``--sim``:

    python show_tm1638.py --sim demo

If nothing lights up on the Jetson, run ``--check`` first.  It reports whether
``Jetson.GPIO`` is importable, whether the pins can be configured, and prints
the wiring table.  ``--require-hardware`` disables the automatic simulation
fallback, so a missing GPIO library becomes an error instead of a silent
simulation.

In simulation mode the LEDs / display are printed to the terminal.
"""

from __future__ import annotations

import argparse
import platform
import sys
import time
from collections.abc import Iterable, Sequence

# ---------------------------------------------------------------------------
# 7-segment font (copied from rpi_TM1638/Font.py)
#
# Bit layout:
#      -- 0 --
#     |       |
#     5       1
#     |       |
#      -- 6 --
#     |       |
#     4       2
#     |       |
#      -- 3 --   o 7
# ---------------------------------------------------------------------------
FONT = {
    " ": 0b00000000,
    "!": 0b10000110,
    '"': 0b00100010,
    "(": 0b00110000,
    ")": 0b00000110,
    ",": 0b00000100,
    "-": 0b01000000,
    ".": 0b10000000,
    "/": 0b01010010,
    "0": 0b00111111,
    "1": 0b00000110,
    "2": 0b01011011,
    "3": 0b01001111,
    "4": 0b01100110,
    "5": 0b01101101,
    "6": 0b01111101,
    "7": 0b00100111,
    "8": 0b01111111,
    "9": 0b01101111,
    "=": 0b01001000,
    "?": 0b01010011,
    "@": 0b01011111,
    "A": 0b01110111,
    "B": 0b01111111,
    "C": 0b00111001,
    "D": 0b00111111,
    "E": 0b01111001,
    "F": 0b01110001,
    "G": 0b00111101,
    "H": 0b01110110,
    "I": 0b00000110,
    "J": 0b00011111,
    "K": 0b01101001,
    "L": 0b00111000,
    "M": 0b00010101,
    "N": 0b00110111,
    "O": 0b00111111,
    "P": 0b01110011,
    "Q": 0b01100111,
    "R": 0b00110001,
    "S": 0b01101101,
    "T": 0b01111000,
    "U": 0b00111110,
    "V": 0b00101010,
    "W": 0b00011101,
    "X": 0b01110110,
    "Y": 0b01101110,
    "Z": 0b01011011,
    "[": 0b00111001,
    "]": 0b00001111,
    "_": 0b00001000,
    "`": 0b00100000,
    "a": 0b01011111,
    "b": 0b01111100,
    "c": 0b01011000,
    "d": 0b01011110,
    "e": 0b01111011,
    "f": 0b00110001,
    "g": 0b01101111,
    "h": 0b01110100,
    "i": 0b00000100,
    "j": 0b00001110,
    "k": 0b01110101,
    "l": 0b00110000,
    "m": 0b01010101,
    "n": 0b01010100,
    "o": 0b01011100,
    "p": 0b01110011,
    "q": 0b01100111,
    "r": 0b01010000,
    "s": 0b01101101,
    "t": 0b01111000,
    "u": 0b00011100,
    "v": 0b00101010,
    "w": 0b00011101,
    "x": 0b01110110,
    "y": 0b01101110,
    "z": 0b01000111,
    "{": 0b01000110,
    "|": 0b00000110,
    "}": 0b01110000,
    "~": 0b00000001,
}

# TM1638 commands
WRITE_MODE = 0x00
INCR_ADDR = 0x00
FIXED_ADDR = 0x04
SEGMENT_BASE = 0xC0

# Jetson 40-pin header wiring used by this script.
WIRING = (
    ("VCC", "1", "3.3V", ""),
    ("GND", "6", "GND", ""),
    ("STB", "11", "GPIO17", "BCM 17"),
    ("CLK", "13", "GPIO27", "BCM 27"),
    ("DIO", "15", "GPIO22", "BCM 22"),
)


def print_wiring() -> None:
    """Print the physical pin mapping for the TM1638 board."""

    print("TM1638 -> Jetson 40PIN")
    print(f"{'信号':<6}{'物理引脚':<10}{'GPIO':<10}说明")
    for signal, pin, gpio, note in WIRING:
        print(f"{signal:<6}{pin:<10}{gpio:<10}{note}")
    print("\n代码使用 BCM 编号：STB=17, CLK=27, DIO=22")
    print("如果 BCM 映射不一致，可改用物理引脚：")
    print("  python show_tm1638.py --pin-mode board --stb 11 --clk 13 --dio 15 demo")
    print("\n如果 3.3V 供电完全不亮，可尝试把 VCC 接到 5V（物理引脚 2 或 4），")
    print("GND 保持引脚 6；部分模块在 5V 下才足够亮，必要时请加电平转换。")


_GPIO_IMPORT_ERROR: str | None = None


def _load_gpio():
    """Import Jetson.GPIO, or return None when it is unavailable."""

    global _GPIO_IMPORT_ERROR
    try:
        import Jetson.GPIO as GPIO

        _GPIO_IMPORT_ERROR = None
        return GPIO
    except Exception as exc:  # pragma: no cover - depends on the host
        _GPIO_IMPORT_ERROR = f"{type(exc).__name__}: {exc}"
        return None


def _text_to_segments(text: str) -> list[int]:
    """Convert text to the 8 segment bytes used by the display.

    A '.' is merged into the previous digit (as in the original driver).  Any
    character missing from FONT is replaced by a space.
    """

    values: list[int] = []
    for char in text:
        if char == "." and values:
            values[-1] |= 0x80
        else:
            values.append(FONT.get(char, FONT[" "]))

    values = values[:8]
    values.extend([FONT[" "]] * (8 - len(values)))
    return values


class TM1638:
    """Control one TM1638 board: 8 LEDs and 8 digits."""

    def __init__(
        self,
        stb: int = 17,
        clk: int = 27,
        dio: int = 22,
        brightness: int = 3,
        simulate: bool = False,
        pin_mode: str = "bcm",
        delay_us: float = 5.0,
    ) -> None:
        self._stb = stb
        self._clk = clk
        self._dio = dio
        self._brightness = brightness & 0x07
        self._pin_mode = pin_mode.lower()
        if self._pin_mode not in {"bcm", "board"}:
            raise ValueError("pin_mode 只能是 'bcm' 或 'board'")
        self._delay = max(0.0, float(delay_us)) / 1_000_000

        self._gpio = None if simulate else _load_gpio()
        self.simulated = self._gpio is None

        self._leds = [False] * 8
        self._segments = [0] * 8
        self._closed = False

        if self.simulated:
            if simulate:
                print("[sim] 已按 --sim 进入模拟模式（不会驱动真实 GPIO）")
            else:
                print("=" * 64)
                print("警告：未检测到 Jetson.GPIO，已自动进入模拟模式！")
                print("      这不会点亮真实 LED / 数码管。")
                if _GPIO_IMPORT_ERROR:
                    print(f"      原因: {_GPIO_IMPORT_ERROR}")
                print("      运行 python show_tm1638.py --check 查看详情。")
                print("=" * 64)
            print(
                "[sim] TM1638 simulated "
                f"(stb={stb}, clk={clk}, dio={dio}, brightness={self._brightness})"
            )
            return

        GPIO = self._gpio
        if hasattr(GPIO, "setwarnings"):
            GPIO.setwarnings(False)
        mode = GPIO.BOARD if self._pin_mode == "board" else GPIO.BCM
        GPIO.setmode(mode)
        GPIO.setup(self._stb, GPIO.OUT)
        GPIO.setup(self._clk, GPIO.OUT)
        GPIO.setup(self._dio, GPIO.OUT)

        self._write_pin(self._stb, True)
        self._write_pin(self._clk, True)
        self._write_pin(self._dio, True)
        time.sleep(0.05)

        # Turn display on and set brightness (0-7).
        self._send_command(0x88 | self._brightness)
        self.clear_all()

    @property
    def stb(self) -> int:
        return self._stb

    @property
    def clk(self) -> int:
        return self._clk

    @property
    def dio(self) -> int:
        return self._dio

    @property
    def pin_mode(self) -> str:
        return self._pin_mode

    # ------------------------------------------------------------------ LEDs
    def set_led(self, index: int, on: bool) -> None:
        """Set one LED. ``index`` is 0-based (0 is LED 1 on the board)."""

        if not 0 <= index < 8:
            raise ValueError(f"LED 序号必须在 0..7 之间，收到 {index}")

        self._leds[index] = bool(on)
        if self.simulated:
            print(f"[sim] LED {index + 1} -> {'ON' if on else 'OFF'}")
            return
        self._write_byte(index * 2 + 1, 1 if on else 0)

    def set_leds(self, states: Sequence[bool]) -> None:
        """Set all 8 LEDs from a boolean sequence."""

        states = list(states)[:8]
        for index in range(8):
            self.set_led(index, states[index] if index < len(states) else False)

    def led_on(self, *indexes: int) -> None:
        for index in indexes:
            self.set_led(index, True)

    def led_off(self, *indexes: int) -> None:
        for index in indexes:
            self.set_led(index, False)

    def all_leds(self, on: bool) -> None:
        for index in range(8):
            self.set_led(index, on)

    def clear_leds(self) -> None:
        self.all_leds(False)

    # -------------------------------------------------------------- 7-segment
    def show(self, text: str) -> None:
        """Display up to 8 characters (left aligned)."""

        values = _text_to_segments(text)
        self._segments = values

        if self.simulated:
            print(f"[sim] display: {text[:8]!r}  raw={values}")
            return

        # The digits live at even addresses: 0x00, 0x02, ... 0x0E.
        # The odd addresses are the LEDs, so write each digit separately with
        # a fixed-address command instead of using auto-increment.
        for index, value in enumerate(values):
            self._write_byte(index * 2, value)

    def set_segment(self, index: int, char: str) -> None:
        """Display one character at digit ``index`` (0-based)."""

        self.set_segment_bits(index, FONT.get(char, FONT[" "]))

    def set_segment_bits(self, index: int, value: int) -> None:
        """Write a raw segment bitmask to one digit (for advanced testing)."""

        if not 0 <= index < 8:
            raise ValueError(f"数码管序号必须在 0..7 之间，收到 {index}")

        self._segments[index] = value & 0xFF
        if self.simulated:
            print(f"[sim] digit {index + 1} raw=0x{value & 0xFF:02X}")
            return
        self._write_byte(index * 2, value & 0xFF)

    def clear_display(self) -> None:
        """Clear only the 8 digits; LEDs are left unchanged."""

        self.show(" " * 8)

    def clear_all(self) -> None:
        """Clear both digits and LEDs."""

        self._leds = [False] * 8
        self._segments = [0] * 8

        if self.simulated:
            print("[sim] clear display + LEDs")
            return

        self._stb_low()
        self._send_byte(0x40 | WRITE_MODE | INCR_ADDR)
        self._stb_high()

        self._stb_low()
        self._send_byte(SEGMENT_BASE)
        for _ in range(16):
            self._send_byte(0x00)
        self._stb_high()

    # ---------------------------------------------------------------- cleanup
    def test_pins(self, rounds: int = 2, interval: float = 0.5) -> None:
        """Toggle STB/CLK/DIO so the wiring can be checked with a meter.

        This is a diagnostic helper.  While it runs, each pin is driven high
        and low for ``interval`` seconds.  Afterwards the display is
        re-initialised.
        """

        if self.simulated:
            print("[sim] 模拟模式不会真正翻转引脚")
            return

        print("引脚自检：用万用表测量 STB / CLK / DIO 对 GND 的电压")
        print(f"每个引脚会高/低各保持 {interval:g} 秒，共 {rounds} 轮。")
        for name, pin in (("STB", self._stb), ("CLK", self._clk), ("DIO", self._dio)):
            print(f"  正在测试 {name} (pin {pin}) ...")
            for _ in range(rounds):
                self._write_pin(pin, True)
                time.sleep(interval)
                self._write_pin(pin, False)
                time.sleep(interval)

        # Restore the idle state and re-initialise the board.
        self._write_pin(self._stb, True)
        self._write_pin(self._clk, True)
        self._write_pin(self._dio, True)
        self._send_command(0x88 | self._brightness)
        self.clear_all()
        print("引脚自检结束。")

    def close(self) -> None:
        if self._closed:
            return
        self._closed = True
        if self._gpio is None:
            return
        try:
            self._gpio.cleanup([self._stb, self._clk, self._dio])
        except Exception:
            try:
                self._gpio.cleanup()
            except Exception:
                pass

    def __enter__(self) -> TM1638:
        return self

    def __exit__(self, *_exc) -> None:
        self.close()

    # ---------------------------------------------------------------- internal
    def _send_command(self, command: int) -> None:
        self._stb_low()
        self._send_byte(command)
        self._stb_high()

    def _write_byte(self, address: int, value: int) -> None:
        self._stb_low()
        self._send_byte(0x40 | WRITE_MODE | FIXED_ADDR)
        self._stb_high()

        self._stb_low()
        self._send_byte(SEGMENT_BASE | (address & 0x0F))
        self._send_byte(value & 0xFF)
        self._stb_high()

    def _set_data_mode(self, write_mode: int, address_mode: int) -> None:
        self._send_byte(0x40 | write_mode | address_mode)

    def _send_byte(self, value: int) -> None:
        for _ in range(8):
            self._write_pin(self._clk, False)
            self._sleep()
            self._write_pin(self._dio, bool(value & 1))
            self._sleep()
            self._write_pin(self._clk, True)
            self._sleep()
            value >>= 1

    def _sleep(self) -> None:
        if self._delay:
            time.sleep(self._delay)

    def _stb_low(self) -> None:
        self._write_pin(self._stb, False)

    def _stb_high(self) -> None:
        self._write_pin(self._stb, True)

    def _write_pin(self, pin: int, value: bool) -> None:
        if self._gpio is None:
            return
        self._gpio.output(pin, self._gpio.HIGH if value else self._gpio.LOW)


# ---------------------------------------------------------------------------
# Command line helpers
# ---------------------------------------------------------------------------
def _parse_numbers(raw: Iterable[str]) -> list[int]:
    """Parse 1-based LED numbers from the command line to 0-based."""

    numbers: list[int] = []
    for item in raw:
        try:
            number = int(item)
        except ValueError:
            raise ValueError(f"不是有效的序号: {item!r}") from None
        if not 1 <= number <= 8:
            raise ValueError(f"序号必须在 1..8 之间，收到 {number}")
        numbers.append(number - 1)
    return numbers


def run_demo(board: TM1638) -> None:
    print(
        f"引脚: STB={board.stb}, CLK={board.clk}, DIO={board.dio} "
        f"(mode={board.pin_mode})"
    )
    print("演示：依次点亮 8 个 LED")
    for index in range(8):
        board.set_led(index, True)
        time.sleep(0.15)
    time.sleep(0.5)
    board.clear_leds()

    print("演示：数码管显示 12345678 / HELLO / TM1638")
    for text in ("12345678", "HELLO", "TM1638"):
        board.show(text)
        time.sleep(0.8)
    board.clear_display()
    print("演示结束")


def run_menu(board: TM1638) -> None:
    menu = """
========== TM1638 测试菜单 ==========
1. 点亮指定 LED
2. 关闭指定 LED
3. 全部 LED 点亮
4. 全部 LED 关闭
5. 数码管显示文本
6. 清空数码管
7. 运行演示
0. 退出
=====================================
"""
    while True:
        print(menu)
        try:
            choice = input("请选择> ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            return

        try:
            if choice == "1":
                board.led_on(*_parse_numbers(input("LED 序号(1-8，空格分隔)> ").split()))
            elif choice == "2":
                board.led_off(*_parse_numbers(input("LED 序号(1-8，空格分隔)> ").split()))
            elif choice == "3":
                board.all_leds(True)
            elif choice == "4":
                board.clear_leds()
            elif choice == "5":
                board.show(input("要显示的文本(最多 8 个字符)> "))
            elif choice == "6":
                board.clear_display()
            elif choice == "7":
                run_demo(board)
            elif choice == "0":
                return
            else:
                print("无效选项")
        except (ValueError, RuntimeError) as exc:
            print(f"错误: {exc}")


def run_selftest(board: TM1638) -> None:
    """Toggle the GPIO pins, then light every LED and digit."""

    if board.simulated:
        print("模拟模式：跳过真实引脚自检。")
        return

    board.test_pins()
    print("点亮全部 LED，并显示 88888888 ...")
    board.all_leds(True)
    board.show("88888888")
    time.sleep(2)
    board.clear_all()
    print("自检结束。")


def run_check(args: argparse.Namespace) -> int:
    """Report whether Jetson.GPIO and the configured pins are usable."""

    print("=== TM1638 / Jetson.GPIO 检查（GPIO 配置）===")
    print(f"Python:   {sys.version.split()[0]}")
    print(f"Platform: {platform.platform()}")
    print(f"引脚模式: {args.pin_mode.upper()}")
    print(f"引脚:     STB={args.stb}  CLK={args.clk}  DIO={args.dio}")

    gpio = _load_gpio()
    if gpio is None:
        print("\nJetson.GPIO: 不可用")
        if _GPIO_IMPORT_ERROR:
            print(f"原因: {_GPIO_IMPORT_ERROR}")
        print("\n在 Jetson 上安装：")
        print("  sudo apt-get install python3-pip")
        print("  sudo pip3 install Jetson.GPIO")
        print("  sudo groupadd -f -r gpio")
        print("  sudo usermod -a -G gpio $USER")
        print("  # 重新登录或重启后再试")
        return 1

    version = getattr(gpio, "__version__", "unknown")
    print(f"\nJetson.GPIO: 可用（版本 {version}）")

    try:
        if hasattr(gpio, "setwarnings"):
            gpio.setwarnings(False)
        mode = gpio.BOARD if args.pin_mode == "board" else gpio.BCM
        gpio.setmode(mode)
        for name, pin in (
            ("STB", args.stb),
            ("CLK", args.clk),
            ("DIO", args.dio),
        ):
            gpio.setup(pin, gpio.OUT)
            print(f"  {name}: pin {pin} -> 输出模式 OK")

        gpio.cleanup([args.stb, args.clk, args.dio])
    except Exception as exc:  # pragma: no cover - depends on the host
        print(f"\nGPIO 初始化失败: {type(exc).__name__}: {exc}")
        print("提示：可能需要 sudo，或把当前用户加入 gpio 组。")
        return 1

    print("\nGPIO 初始化: 成功")
    print("说明：本检查只验证 GPIO 能否配置，")
    print("      不能单独证明 STB/CLK/DIO 已经正确连到 TM1638。")
    print_wiring()
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="TM1638 独立测试工具（LED / 数码管）",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("--stb", type=int, default=17, help="STB 引脚，默认 GPIO17")
    parser.add_argument("--clk", type=int, default=27, help="CLK 引脚，默认 GPIO27")
    parser.add_argument("--dio", type=int, default=22, help="DIO 引脚，默认 GPIO22")
    parser.add_argument(
        "--brightness", type=int, default=3, choices=range(8), help="亮度 0-7，默认 3"
    )
    parser.add_argument(
        "--pin-mode",
        choices=["bcm", "board"],
        default="bcm",
        help="引脚编号方式：bcm（默认）或 board（物理引脚）",
    )
    parser.add_argument(
        "--physical",
        action="store_true",
        help="使用 40PIN 物理引脚号（等价于 --pin-mode board 且引脚为 11/13/15）",
    )
    parser.add_argument(
        "--delay-us",
        type=float,
        default=5.0,
        help="每个时钟边沿额外延时（微秒），默认 5；接线很长时可试 10",
    )
    parser.add_argument(
        "--sim", action="store_true", help="强制模拟模式（没有 Jetson.GPIO 时自动启用）"
    )
    parser.add_argument(
        "--require-hardware",
        action="store_true",
        help="没有 Jetson.GPIO 时直接报错，而不是自动进入模拟模式",
    )
    parser.add_argument(
        "--wiring", action="store_true", help="打印 TM1638 与 Jetson 40PIN 的接线表"
    )
    parser.add_argument(
        "--check", action="store_true", help="检查 Jetson.GPIO 和引脚是否可用"
    )
    parser.add_argument(
        "--selftest", action="store_true", help="翻转引脚并点亮全部 LED / 数码管"
    )
    sub = parser.add_subparsers(dest="command")

    sub.add_parser("demo", help="运行 LED / 数码管演示")
    sub.add_parser("menu", help="交互式菜单（默认）")
    sub.add_parser("clear", help="清空数码管和 LED")
    sub.add_parser("text", help="在数码管上显示文本").add_argument("value")

    led = sub.add_parser("led", help="控制 LED")
    led.add_argument("action", choices=["on", "off", "all", "clear"])
    led.add_argument("numbers", nargs="*", help="LED 序号 1-8（on/off 时使用）")

    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)

    if args.physical:
        args.pin_mode = "board"
        if args.stb == 17:
            args.stb = 11
        if args.clk == 27:
            args.clk = 13
        if args.dio == 22:
            args.dio = 15

    if args.wiring:
        print_wiring()
        return 0

    if args.check:
        return run_check(args)

    if not args.sim and args.require_hardware and _load_gpio() is None:
        print("错误：未检测到 Jetson.GPIO，且指定了 --require-hardware。")
        if _GPIO_IMPORT_ERROR:
            print(f"原因: {_GPIO_IMPORT_ERROR}")
        print("请先运行 python show_tm1638.py --check 查看详情。")
        return 1

    board = TM1638(
        stb=args.stb,
        clk=args.clk,
        dio=args.dio,
        brightness=args.brightness,
        simulate=args.sim,
        pin_mode=args.pin_mode,
        delay_us=args.delay_us,
    )

    try:
        command = args.command or "menu"

        if args.selftest:
            run_selftest(board)
        elif command == "demo":
            run_demo(board)
        elif command == "menu":
            run_menu(board)
        elif command == "clear":
            board.clear_all()
        elif command == "text":
            board.show(args.value)
        elif command == "led":
            try:
                numbers = _parse_numbers(args.numbers)
            except ValueError as exc:
                raise SystemExit(str(exc)) from None
            if args.action == "on":
                if not numbers:
                    raise SystemExit("led on 需要至少一个 LED 序号，例如: led on 1 3")
                board.led_on(*numbers)
            elif args.action == "off":
                if not numbers:
                    raise SystemExit("led off 需要至少一个 LED 序号，例如: led off 2")
                board.led_off(*numbers)
            elif args.action == "all":
                board.all_leds(True)
            elif args.action == "clear":
                board.clear_leds()
        else:
            raise SystemExit(f"未知命令: {command}")
    finally:
        board.close()

    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except BrokenPipeError:
        sys.exit(0)
