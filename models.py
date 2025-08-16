from sqlalchemy import Column, Integer, String, DateTime, Boolean, Text, Float, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
from config import DATABASE_URL

Base = declarative_base()

class User(Base):
    """メインテーブル：10個の列を持つユーザーテーブル"""
    __tablename__ = 'users'

    # キー項目
    id = Column(Integer, primary_key=True)

    # その他の列（9個）
    username = Column(String(50), nullable=False, unique=True)
    email = Column(String(100), nullable=False, unique=True)
    first_name = Column(String(50), nullable=True)
    last_name = Column(String(50), nullable=True)
    age = Column(Integer, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    bio = Column(Text, nullable=True)
    score = Column(Float, default=0.0)

class UserBasic(Base):
    """分割テーブル：キー項目と基本的な情報のみ"""
    __tablename__ = 'users'
    __table_args__ = {'extend_existing': True}

    # キー項目
    id = Column(Integer, primary_key=True)

    # 基本的な列のみ
    username = Column(String(50), nullable=False, unique=True)
    email = Column(String(100), nullable=False, unique=True)
    is_active = Column(Boolean, default=True)

class UserProfile(Base):
    """分割テーブル：キー項目とプロフィール情報のみ"""
    __tablename__ = 'users'
    __table_args__ = {'extend_existing': True}

    # キー項目
    id = Column(Integer, primary_key=True)

    # プロフィール関連の列のみ
    first_name = Column(String(50), nullable=True)
    last_name = Column(String(50), nullable=True)
    age = Column(Integer, nullable=True)
    bio = Column(Text, nullable=True)
    score = Column(Float, default=0.0)

# クリーンなモデル（onupdateトリガーなし）
class UserClean(Base):
    """クリーンなユーザーテーブル（onupdateトリガーなし）"""
    __tablename__ = 'users_clean'

    # キー項目
    id = Column(Integer, primary_key=True)

    # その他の列（onupdateトリガーなし）
    username = Column(String(50), nullable=False, unique=True)
    email = Column(String(100), nullable=False, unique=True)
    first_name = Column(String(50), nullable=True)
    last_name = Column(String(50), nullable=True)
    age = Column(Integer, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow)  # onupdate削除
    bio = Column(Text, nullable=True)
    score = Column(Float, default=0.0)

class UserBasicClean(Base):
    """分割テーブル：キー項目と基本的な情報のみ（クリーン版）"""
    __tablename__ = 'users_clean'
    __table_args__ = {'extend_existing': True}

    # キー項目
    id = Column(Integer, primary_key=True)

    # 基本的な列のみ
    username = Column(String(50), nullable=False, unique=True)
    email = Column(String(100), nullable=False, unique=True)
    is_active = Column(Boolean, default=True)

class UserProfileClean(Base):
    """分割テーブル：キー項目とプロフィール情報のみ（クリーン版）"""
    __tablename__ = 'users_clean'
    __table_args__ = {'extend_existing': True}

    # キー項目
    id = Column(Integer, primary_key=True)

    # プロフィール関連の列のみ
    first_name = Column(String(50), nullable=True)
    last_name = Column(String(50), nullable=True)
    age = Column(Integer, nullable=True)
    bio = Column(Text, nullable=True)
    score = Column(Float, default=0.0)

# データベース接続設定
engine = create_engine(DATABASE_URL, echo=True)  # echo=TrueでSQLログを出力
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def get_db():
    """データベースセッションを取得"""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
