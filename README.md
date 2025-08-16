# SQLAlchemy動作確認プロジェクト

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

このプロジェクトは、SQLAlchemyの以下の動作を確認するための環境です：

1. **変更監視の確認**: 1つの列のみを更新した場合、UPDATE文で更新されるのはその1つの列だけか
2. **分割テーブルクラスの動作確認**: キー項目と一部の列だけを抽出した分割テーブルクラスでのSELECT/UPDATE動作
3. **onupdateトリガーの動作確認**: 自動更新機能の動作とその影響の確認

## プロジェクト構成

```
sqlalchemy-playground/
├── .gitignore             # Git除外設定
├── LICENSE                # MITライセンス
├── README.md              # プロジェクト説明
├── requirements.txt       # Python依存関係
├── config.py              # SQLiteデータベース設定
├── models.py              # SQLAlchemyモデル定義
└── test_sqlalchemy.py     # 統合動作確認スクリプト
```

## セットアップ手順

### 1. リポジトリのクローン

```bash
git clone https://github.com/varubogu/sqlalchemy-playground.git
cd sqlalchemy-playground
```

### 2. 仮想環境の作成とアクティベート

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# または
venv\Scripts\activate  # Windows
```

### 3. 依存関係のインストール

```bash
pip install -r requirements.txt
```

### 4. 動作確認の実行

```bash
# 統合テスト（onupdateトリガーあり・なしの両方をテスト）
python test_sqlalchemy.py
```

## テスト内容

### 1. onupdateトリガーありでのテスト
- `User`モデルで1つの列（`score`）のみを更新
- 生成されるUPDATE文に`updated_at`列も含まれることを確認
- 自動更新機能の動作確認

### 2. onupdateトリガーなしでのテスト
- `UserClean`モデルで1つの列（`score`）のみを更新
- 生成されるUPDATE文が該当列のみであることを確認
- 純粋な変更監視の動作確認

### 3. 分割テーブルテスト
- `UserBasic`/`UserBasicClean`: キー項目 + 基本的な情報
- 各分割テーブルでSELECT/UPDATEを実行し、生成されるSQLを確認
- 定義された列のみが更新対象となることを確認

### 4. 比較分析
- onupdateトリガーあり・なしの動作の違いを比較
- パフォーマンスへの影響を分析
- 実用的な使い分けの指針を提供

## テーブル構造

### メインテーブル（users）
| 列名 | 型 | 説明 |
|------|----|----|
| id | Integer | 主キー |
| username | String(50) | ユーザー名 |
| email | String(100) | メールアドレス |
| first_name | String(50) | 名 |
| last_name | String(50) | 姓 |
| age | Integer | 年齢 |
| is_active | Boolean | アクティブ状態 |
| created_at | DateTime | 作成日時 |
| updated_at | DateTime | 更新日時 |
| bio | Text | 自己紹介 |
| score | Float | スコア |

## 確認ポイント

1. **変更監視**: `echo=True`でSQLログが出力されるため、UPDATE文の内容を確認
2. **分割テーブル**: 各分割テーブルで取得・更新される列が期待通りか確認
3. **パフォーマンス**: 不要な列の更新が発生していないか確認
4. **onupdateトリガー**: 自動更新機能の動作とその影響を確認

## 重要な発見

### SQLAlchemyの変更監視機能
- 実際に変更された列のみがUPDATE文に含まれる
- 変更監視は正常に動作している

### onupdateトリガーの影響
- `onupdate=datetime.utcnow`が設定されていると、意図しない列の更新が発生
- 更新日時の自動記録には便利だが、パフォーマンスに影響する可能性

### 分割テーブルクラス
- 定義された列のみが更新対象となる
- SELECT文では全列が取得される（期待される動作）

## ライセンス

このプロジェクトは [MIT License](LICENSE) の下で公開されています。


## 免責事項

このプロジェクトは教育・学習目的で作成されています。本番環境での使用は自己責任で行ってください。
