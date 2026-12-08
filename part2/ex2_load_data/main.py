import shutil
import pandas as pd
from .inheritance import *
from .composition import *
from pathlib import Path
from part2.utility.logs import get_logger

def delete_delta_files(path: Path):  # hàm phụ giúp xóa các file cũ
    for item in path.iterdir():
        if item.is_file() or item.is_symlink():
            item.unlink()
        elif item.is_dir():
            shutil.rmtree(item)

def main():
    print("MSSV: 25120125 | Tên: Nguyễn Hữu Phúc\n")

    logger = get_logger("load_data")

    part2_path = Path(__file__).resolve().parents[1]
    stage_dir = part2_path / "stage"
    target_path = part2_path / "target"
    delta_path = target_path / "delta"
    parquet_path = target_path / "parquet"
    delta_path.mkdir(parents=True, exist_ok=True)
    parquet_path.mkdir(parents=True, exist_ok=True)

    db_df = pd.read_csv(str(stage_dir / "db_data.csv"))
    graphql_df = pd.read_csv(str(stage_dir / "graphql_data.csv"))
    json_df = pd.read_csv(str(stage_dir / "json_data.csv"))
    df_final = pd.concat([db_df, graphql_df, json_df], ignore_index=True)

    delete_delta_files(delta_path)  # xóa các file delta cũ

    logger.info("Implement using inheritance\n")
    delta_writer = DeltaLakeWriter(str(delta_path / "ihr_delta"))
    parquet_writer = ParquetFileWriter(str(parquet_path / "ihr_question.parquet"))
    try:
        delta_writer.merge_upsert(df_final, "questionId")
        delta_writer.write_overwrite(df_final)
        print("  === Successfully loading delta format into target ===")

        parquet_writer.merge_upsert(df_final, "questionId")
        parquet_writer.write_overwrite(df_final)
        print("  === Successfully loading parquet format into target ===")
    except Exception as e:
        print(f"  !!!Error while load data into target type: {type(e).__name__} :{e}")

    logger.info("Implement using composition\n")
    delta_load = TargetLoad(
        write_strategy=Merge(str(delta_path / "cpt_delta"), "questionId")
    )
    parquet_load = TargetLoad(
        write_strategy=Overwrite(str(parquet_path / "cpt_question.parquet"))
    )
    try:
        delta_load.save(df_final)
        print("  === Successfully loading delta format into target ===")
        parquet_load.save(df_final)
        print("  === Successfully loading parquet format into target ===")
    except Exception as e:
        print(f"  !!!Error while load data into target type: {type(e).__name__} :{e}")


if __name__ == "__main__":
    main()
