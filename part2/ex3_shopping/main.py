from .composition import *
from .inheritance import *
from part2.utility.logs import get_logger

def main() -> None:
    print("MSSV: 25120125 | Tên: Nguyễn Hữu Phúc\n")
    logger = get_logger("shopping")

    sample_items = ["Áo", "Quần", "Giày"]

    logger.info("Implement using Inheritance")
    inh_cart = ICountingCart()
    inh_cart.add_all(sample_items)
    print(f"Sản phẩm trong giỏ : {inh_cart.get_items()}")
    print(f"Số lượng thực tế: {inh_cart.added_count}\n")

    logger.info("Implement using Composition")
    comp_cart = CCountingCart(cart=CStandardCart())
    comp_cart.add_all(sample_items)
    print(f"Sản phẩm trong giỏ : {comp_cart.get_items()}")
    print(f"Số lượng thực tế: {comp_cart.added_count}\n")


if __name__ == "__main__":
    main()