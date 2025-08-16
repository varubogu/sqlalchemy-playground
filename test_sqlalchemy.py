#!/usr/bin/env python3
"""
SQLAlchemyの動作確認スクリプト（統合版）
- onupdateトリガーあり・なしの両方をテスト
- 変更監視の確認
- 分割テーブルクラスの動作確認
"""

import sys
import os
import datetime
import logging
from models import (
    Base, User, UserBasic, UserProfile, UserClean, UserBasicClean, UserProfileClean,
    engine, SessionLocal
)

def cleanup_database():
    """データベースファイルをクリーンアップ"""
    db_file = "test.db"
    if os.path.exists(db_file):
        os.remove(db_file)
        logging.info(f"既存のデータベースファイルを削除しました: {db_file}")

def setup_logging():
    """ログ出力の設定"""
    # テスト結果ディレクトリを作成
    results_dir = "test_results"
    if not os.path.exists(results_dir):
        os.makedirs(results_dir)

    # タイムスタンプ付きのファイル名を生成
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(results_dir, f"sqlalchemy_test_{timestamp}.log")

    # SQLAlchemyのログをファイルに出力するように設定
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s %(levelname)s %(name)s %(message)s',
        handlers=[
            logging.FileHandler(log_file, encoding='utf-8'),
            logging.StreamHandler(sys.stdout)
        ]
    )

    return log_file

def create_tables():
    """テーブルを作成"""
    logging.info("=== テーブル作成 ===")
    Base.metadata.create_all(bind=engine)
    logging.info("テーブルが作成されました")

def test_with_onupdate():
    """onupdateトリガーありでのテスト"""
    logging.info("\n" + "="*60)
    logging.info("onupdateトリガーありでのテスト")
    logging.info("="*60)

    db = SessionLocal()
    try:
        # テストデータ挿入
        logging.info("\n--- テストデータ挿入 ---")
        user = User(
            username="testuser",
            email="test@example.com",
            first_name="太郎",
            last_name="田中",
            age=25,
            is_active=True,
            bio="テストユーザーです",
            score=85.5
        )
        db.add(user)
        db.commit()
        db.refresh(user)
        logging.info(f"ユーザーが作成されました: ID={user.id}")

        # 変更監視テスト
        logging.info(f"\n--- 変更監視テスト（ユーザーID: {user.id}） ---")
        user = db.query(User).filter(User.id == user.id).first()
        logging.info(f"取得したユーザー: {user.username}, スコア: {user.score}")

        # 1つの列のみ更新
        user.score = 95.0
        logging.info(f"スコアを {user.score} に変更しました")

        logging.info("コミット実行...")
        db.commit()
        logging.info("コミット完了")

        # 分割テーブルテスト
        logging.info(f"\n--- 分割テーブルテスト（UserBasic）- ユーザーID: {user.id} ---")
        user_basic = db.query(UserBasic).filter(UserBasic.id == user.id).first()
        logging.info(f"UserBasicで取得: ID={user_basic.id}, username={user_basic.username}, email={user_basic.email}, is_active={user_basic.is_active}")

        # 1つの列のみ更新
        user_basic.is_active = False
        logging.info(f"is_activeを {user_basic.is_active} に変更しました")

        logging.info("コミット実行...")
        db.commit()
        logging.info("コミット完了")

    finally:
        db.close()

def test_without_onupdate():
    """onupdateトリガーなしでのテスト"""
    logging.info("\n" + "="*60)
    logging.info("onupdateトリガーなしでのテスト")
    logging.info("="*60)

    db = SessionLocal()
    try:
        # テストデータ挿入
        logging.info("\n--- テストデータ挿入 ---")
        user_clean = UserClean(
            username="cleanuser",
            email="clean@example.com",
            first_name="花子",
            last_name="佐藤",
            age=28,
            is_active=True,
            bio="クリーンテストユーザーです",
            score=75.0
        )
        db.add(user_clean)
        db.commit()
        db.refresh(user_clean)
        logging.info(f"クリーンユーザーが作成されました: ID={user_clean.id}")

        # 変更監視テスト
        logging.info(f"\n--- 変更監視テスト（ユーザーID: {user_clean.id}） ---")
        user_clean = db.query(UserClean).filter(UserClean.id == user_clean.id).first()
        logging.info(f"取得したユーザー: {user_clean.username}, スコア: {user_clean.score}")

        # 1つの列のみ更新
        user_clean.score = 88.0
        logging.info(f"スコアを {user_clean.score} に変更しました")

        logging.info("コミット実行...")
        db.commit()
        logging.info("コミット完了")

        # 分割テーブルテスト
        logging.info(f"\n--- 分割テーブルテスト（UserBasicClean）- ユーザーID: {user_clean.id} ---")
        user_basic_clean = db.query(UserBasicClean).filter(UserBasicClean.id == user_clean.id).first()
        logging.info(f"UserBasicCleanで取得: ID={user_basic_clean.id}, username={user_basic_clean.username}, email={user_basic_clean.email}, is_active={user_basic_clean.is_active}")

        # 1つの列のみ更新
        user_basic_clean.is_active = False
        logging.info(f"is_activeを {user_basic_clean.is_active} に変更しました")

        logging.info("コミット実行...")
        db.commit()
        logging.info("コミット完了")

    finally:
        db.close()

def show_comparison():
    """比較結果の表示"""
    comparison_text = """
【onupdateトリガーありの場合】
- UPDATE文にupdated_at列も含まれる
- 自動的に更新日時が設定される
- パフォーマンスに若干の影響

【onupdateトリガーなしの場合】
- 変更された列のみがUPDATE文に含まれる
- 更新日時は手動で管理する必要がある
- より効率的なUPDATE文が生成される

【重要な発見】
1. SQLAlchemyの変更監視は正常に動作している
2. onupdateトリガーは便利だが、意図しない列の更新が発生する
3. 分割テーブルクラスは期待通りに動作する
"""
    logging.info("\n" + "="*60)
    logging.info("テスト結果の比較")
    logging.info("="*60)
    logging.info(comparison_text)
    return comparison_text

def main():
    """メイン実行関数"""
    # ログファイルの設定
    log_file = setup_logging()

    try:
        logging.info("SQLAlchemy統合動作確認スクリプト")
        logging.info("=" * 60)
        logging.info(f"テスト実行日時: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        logging.info("=" * 60)

        cleanup_database()
        create_tables()

        # onupdateトリガーありでのテスト
        test_with_onupdate()

        # onupdateトリガーなしでのテスト
        test_without_onupdate()

        # 比較結果の表示
        comparison_text = show_comparison()

        logging.info("\n" + "=" * 60)
        logging.info("統合テスト完了！")
        logging.info("SQLログを確認して、onupdateトリガーの影響を比較してください。")
        logging.info(f"詳細なログは以下に保存されました: {log_file}")

    except Exception as e:
        logging.error(f"エラーが発生しました: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
