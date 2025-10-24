# Data Model: AI个人写作风格技能

**Date**: 2025-01-23  
**Purpose**: Core data entities and relationships for the AI writing assistant  
**Status**: Complete

## Core Entities

### 1. UserProfile (用户档案)

**Description**: 用户的个人基本信息和偏好设置

**Attributes**:
- `user_id`: UUID - 用户唯一标识符
- `username`: String - 用户名
- `email`: String - 邮箱地址 (可选)
- `created_at`: DateTime - 创建时间
- `updated_at`: DateTime - 最后更新时间
- `preferences`: JSON - 用户偏好设置
- `api_keys`: JSON - 各平台API密钥 (加密存储)

**Validation Rules**:
- `user_id`: Required, UUID format
- `username`: Required, 3-50 characters, alphanumeric + underscores
- `email`: Optional, valid email format if provided
- `preferences`: Optional, valid JSON with known schema

**State Transitions**:
- `ACTIVE` → `SUSPENDED` (violation of terms)
- `SUSPENDED` → `ACTIVE` (appeal approved)

### 2. StyleProfile (风格档案)

**Description**: 用户的写作风格特征和学习模型

**Attributes**:
- `profile_id`: UUID - 风格档案唯一标识符
- `user_id`: UUID - 关联用户ID
- `profile_name`: String - 风格档案名称
- `version`: Integer - 档案版本号
- `created_at`: DateTime - 创建时间
- `updated_at`: DateTime - 最后更新时间
- `sample_count`: Integer - 学习样本数量
- `accuracy_score`: Float - 风格相似度基准分数
- `model_data`: JSON - 风格模型数据
- `linguistic_features`: JSON - 语言特征向量
- `semantic_embeddings`: JSON - 语义嵌入数据

**Validation Rules**:
- `profile_id`: Required, UUID format
- `user_id`: Required, must exist in UserProfile
- `profile_name`: Required, 1-100 characters
- `version`: Required, positive integer
- `sample_count`: Required, non-negative integer
- `accuracy_score`: Required, 0.0-1.0 range

**State Transitions**:
- `DRAFT` → `ACTIVE` (sufficient training samples)
- `ACTIVE` → `UPDATING` (retraining in progress)
- `UPDATING` → `ACTIVE` (retraining complete)
- `ACTIVE` → `ARCHIVED` (replaced by newer version)

### 3. PlatformTemplate (平台模板)

**Description**: 各社交媒体平台的格式规范和模板配置

**Attributes**:
- `template_id`: UUID - 模板唯一标识符
- `platform_name`: String - 平台名称
- `platform_code`: String - 平台代码 (weibo, linkedin, twitter, etc.)
- `version`: String - 模板版本
- `created_at`: DateTime - 创建时间
- `updated_at`: DateTime - 最后更新时间
- `is_active`: Boolean - 是否启用
- `constraints`: JSON - 平台约束条件
- `formatting_rules`: JSON - 格式化规则
- `hashtag_rules`: JSON - 话题标签规则
- `media_rules`: JSON - 媒体文件规则

**Validation Rules**:
- `template_id`: Required, UUID format
- `platform_name`: Required, 1-50 characters
- `platform_code`: Required, valid platform identifier
- `version`: Required, semantic version format (x.y.z)
- `constraints`: Required, valid JSON with defined schema

**Predefined Templates**:
- `weibo-v1.0`: 微博平台模板
- `wechat_moments-v1.0`: 朋友圈模板
- `linkedin-v1.0`: LinkedIn平台模板
- `twitter-v1.0`: Twitter平台模板
- `zhihu-v1.0`: 知乎平台模板

### 4. Content (内容)

**Description**: 用户创建和AI生成的内容记录

**Attributes**:
- `content_id`: UUID - 内容唯一标识符
- `user_id`: UUID - 创建用户ID
- `original_text`: Text - 原始输入文本
- `generated_content`: JSON - 各平台生成的内容
- `style_profile_id`: UUID - 使用的风格档案ID
- `content_type`: String - 内容类型 (life_sharing, product_review, opinion, promotion)
- `status`: String - 内容状态 (draft, generated, published, archived)
- `created_at`: DateTime - 创建时间
- `updated_at`: DateTime - 最后更新时间
- `quality_scores`: JSON - 各维度的质量评分
- `platform_feedback`: JSON - 各平台的反馈数据

**Validation Rules**:
- `content_id`: Required, UUID format
- `user_id`: Required, must exist in UserProfile
- `original_text`: Required, max 10,000 characters
- `content_type`: Required, valid content type enum
- `status`: Required, valid status enum

**State Transitions**:
- `draft` → `generated` (AI processing complete)
- `generated` → `published` (user confirms publication)
- `published` → `archived` (user archives or time-based cleanup)

### 5. StyleAnalysis (风格分析)

**Description**: 文本风格分析结果和特征提取

**Attributes**:
- `analysis_id`: UUID - 分析唯一标识符
- `content_id`: UUID - 关联内容ID
- `user_id`: UUID - 用户ID
- `analysis_type`: String - 分析类型 (input_analysis, output_analysis, comparison)
- `linguistic_features`: JSON - 语言学特征
- `sentiment_analysis`: JSON - 情感分析结果
- `readability_metrics`: JSON - 可读性指标
- `vocabulary_analysis`: JSON - 词汇分析
- `sentence_structure`: JSON - 句子结构分析
- `created_at`: DateTime - 分析时间

**Validation Rules**:
- `analysis_id`: Required, UUID format
- `content_id`: Required, must exist in Content
- `analysis_type`: Required, valid analysis type enum
- `linguistic_features`: Required, valid JSON with defined schema

### 6. PlatformPost (平台发布)

**Description**: 各平台的内容发布记录

**Attributes**:
- `post_id`: UUID - 发布记录唯一标识符
- `content_id`: UUID - 关联内容ID
- `platform_code`: String - 平台代码
- `platform_post_id`: String - 平台返回的发布ID
- `published_content`: Text - 实际发布的内容
- `media_urls`: JSON - 媒体文件URL列表
- `post_status`: String - 发布状态 (pending, published, failed, deleted)
- `published_at`: DateTime - 发布时间
- `engagement_metrics`: JSON - 互动数据
- `error_message`: Text - 错误信息 (如果发布失败)

**Validation Rules**:
- `post_id`: Required, UUID format
- `content_id`: Required, must exist in Content
- `platform_code`: Required, valid platform identifier
- `published_content`: Required, max 5,000 characters

**State Transitions**:
- `pending` → `published` (successfully posted)
- `pending` → `failed` (posting failed)
- `published` → `deleted` (deleted by user or platform)

## Entity Relationships

```mermaid
erDiagram
    UserProfile ||--o{ StyleProfile : owns
    UserProfile ||--o{ Content : creates
    UserProfile ||--o{ StyleAnalysis : performs
    
    StyleProfile ||--o{ Content : uses
    StyleProfile ||--o{ StyleAnalysis : generates
    
    Content ||--o{ StyleAnalysis : analyzed_by
    Content ||--o{ PlatformPost : published_as
    
    PlatformTemplate ||--o{ Content : formats
    PlatformTemplate ||--o{ PlatformPost : defines_rules
    
    UserProfile {
        uuid user_id PK
        string username
        string email
        datetime created_at
        datetime updated_at
        json preferences
        json api_keys
    }
    
    StyleProfile {
        uuid profile_id PK
        uuid user_id FK
        string profile_name
        integer version
        datetime created_at
        datetime updated_at
        integer sample_count
        float accuracy_score
        json model_data
        json linguistic_features
        json semantic_embeddings
    }
    
    PlatformTemplate {
        uuid template_id PK
        string platform_name
        string platform_code
        string version
        datetime created_at
        datetime updated_at
        boolean is_active
        json constraints
        json formatting_rules
        json hashtag_rules
        json media_rules
    }
    
    Content {
        uuid content_id PK
        uuid user_id FK
        uuid style_profile_id FK
        text original_text
        json generated_content
        string content_type
        string status
        datetime created_at
        datetime updated_at
        json quality_scores
        json platform_feedback
    }
    
    StyleAnalysis {
        uuid analysis_id PK
        uuid content_id FK
        uuid user_id FK
        string analysis_type
        json linguistic_features
        json sentiment_analysis
        json readability_metrics
        json vocabulary_analysis
        json sentence_structure
        datetime created_at
    }
    
    PlatformPost {
        uuid post_id PK
        uuid content_id FK
        string platform_code
        string platform_post_id
        text published_content
        json media_urls
        string post_status
        datetime published_at
        json engagement_metrics
        text error_message
    }
```

## Database Schema (SQL)

```sql
-- User Profiles
CREATE TABLE user_profiles (
    user_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    username VARCHAR(50) UNIQUE NOT NULL,
    email VARCHAR(255),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    preferences JSONB,
    api_keys JSONB
);

-- Style Profiles
CREATE TABLE style_profiles (
    profile_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES user_profiles(user_id) ON DELETE CASCADE,
    profile_name VARCHAR(100) NOT NULL,
    version INTEGER NOT NULL DEFAULT 1,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    sample_count INTEGER NOT NULL DEFAULT 0,
    accuracy_score FLOAT NOT NULL DEFAULT 0.0,
    model_data JSONB,
    linguistic_features JSONB,
    semantic_embeddings JSONB,
    UNIQUE(user_id, profile_name, version)
);

-- Platform Templates
CREATE TABLE platform_templates (
    template_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    platform_name VARCHAR(50) NOT NULL,
    platform_code VARCHAR(20) UNIQUE NOT NULL,
    version VARCHAR(10) NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    is_active BOOLEAN NOT NULL DEFAULT true,
    constraints JSONB NOT NULL,
    formatting_rules JSONB NOT NULL,
    hashtag_rules JSONB NOT NULL,
    media_rules JSONB NOT NULL
);

-- Content
CREATE TABLE content (
    content_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES user_profiles(user_id) ON DELETE CASCADE,
    style_profile_id UUID REFERENCES style_profiles(profile_id),
    original_text TEXT NOT NULL,
    generated_content JSONB,
    content_type VARCHAR(20) NOT NULL CHECK (content_type IN ('life_sharing', 'product_review', 'opinion', 'promotion')),
    status VARCHAR(20) NOT NULL DEFAULT 'draft' CHECK (status IN ('draft', 'generated', 'published', 'archived')),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT NOW(),
    quality_scores JSONB,
    platform_feedback JSONB
);

-- Style Analysis
CREATE TABLE style_analysis (
    analysis_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    content_id UUID NOT NULL REFERENCES content(content_id) ON DELETE CASCADE,
    user_id UUID NOT NULL REFERENCES user_profiles(user_id) ON DELETE CASCADE,
    analysis_type VARCHAR(20) NOT NULL CHECK (analysis_type IN ('input_analysis', 'output_analysis', 'comparison')),
    linguistic_features JSONB NOT NULL,
    sentiment_analysis JSONB,
    readability_metrics JSONB,
    vocabulary_analysis JSONB,
    sentence_structure JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT NOW()
);

-- Platform Posts
CREATE TABLE platform_posts (
    post_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    content_id UUID NOT NULL REFERENCES content(content_id) ON DELETE CASCADE,
    platform_code VARCHAR(20) NOT NULL,
    platform_post_id VARCHAR(255),
    published_content TEXT NOT NULL,
    media_urls JSONB,
    post_status VARCHAR(20) NOT NULL DEFAULT 'pending' CHECK (post_status IN ('pending', 'published', 'failed', 'deleted')),
    published_at TIMESTAMP WITH TIME ZONE,
    engagement_metrics JSONB,
    error_message TEXT,
    UNIQUE(content_id, platform_code)
);

-- Indexes for performance
CREATE INDEX idx_style_profiles_user_id ON style_profiles(user_id);
CREATE INDEX idx_content_user_id ON content(user_id);
CREATE INDEX idx_content_status ON content(status);
CREATE INDEX idx_style_analysis_content_id ON style_analysis(content_id);
CREATE INDEX idx_platform_posts_content_id ON platform_posts(content_id);
CREATE INDEX idx_platform_posts_platform_code ON platform_posts(platform_code);
```

## JSON Schemas

### User Preferences Schema
```json
{
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
        "language": {"type": "string", "enum": ["zh-CN", "en-US"]},
        "default_platforms": {
            "type": "array",
            "items": {"type": "string", "enum": ["weibo", "wechat_moments", "linkedin", "twitter", "zhihu"]}
        },
        "auto_save": {"type": "boolean"},
        "quality_threshold": {"type": "number", "minimum": 0.0, "maximum": 1.0},
        "ui_theme": {"type": "string", "enum": ["light", "dark", "auto"]},
        "notification_settings": {
            "type": "object",
            "properties": {
                "generation_complete": {"type": "boolean"},
                "post_published": {"type": "boolean"},
                "error_alerts": {"type": "boolean"}
            }
        }
    }
}
```

### Platform Constraints Schema
```json
{
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
        "max_character_length": {"type": "integer"},
        "min_character_length": {"type": "integer"},
        "max_hashtags": {"type": "integer"},
        "max_hashtag_length": {"type": "integer"},
        "max_mentions": {"type": "integer"},
        "allowed_media_types": {
            "type": "array",
            "items": {"type": "string", "enum": ["image", "video", "audio", "document"]}
        },
        "max_media_size_mb": {"type": "integer"},
        "rate_limit_per_hour": {"type": "integer"},
        "forbidden_content": {
            "type": "array",
            "items": {"type": "string"}
        }
    },
    "required": ["max_character_length"]
}
```

### Quality Scores Schema
```json
{
    "$schema": "http://json-schema.org/draft-07/schema#",
    "type": "object",
    "properties": {
        "style_similarity": {"type": "number", "minimum": 0.0, "maximum": 1.0},
        "grammar_correctness": {"type": "number", "minimum": 0.0, "maximum": 1.0},
        "readability_score": {"type": "number", "minimum": 0.0, "maximum": 1.0},
        "engagement_prediction": {"type": "number", "minimum": 0.0, "maximum": 1.0},
        "platform_compliance": {"type": "number", "minimum": 0.0, "maximum": 1.0},
        "overall_quality": {"type": "number", "minimum": 0.0, "maximum": 1.0}
    },
    "required": ["style_similarity", "grammar_correctness", "overall_quality"]
}
```

## Data Access Patterns

### Core Queries
1. **User Style Profile Retrieval**: Get active style profile for user
2. **Content Generation**: Create content with style analysis
3. **Platform Formatting**: Apply platform template to content
4. **Quality Assessment**: Store and retrieve quality scores
5. **Publishing History**: Track platform publication results

### Performance Considerations
- **Indexing Strategy**: User-centric queries optimized by user_id indexes
- **JSON Storage**: Flexible schema for evolving features while maintaining query performance
- **Caching Layer**: Redis caching for frequently accessed style profiles and templates
- **Partitioning**: Content table partitioned by user_id for multi-tenant scalability

### Data Retention Policies
- **Content**: Retain for 2 years, then archive
- **Style Analysis**: Retain for 6 months for learning purposes
- **Platform Posts**: Retain indefinitely for user reference
- **User Profiles**: Retain until account deletion

## Security and Privacy

### Data Encryption
- **API Keys**: Encrypted at rest using AES-256
- **Personal Information**: Encrypted sensitive fields
- **Content Data**: Optional encryption for user privacy

### Access Control
- **User Isolation**: Strict user data segregation
- **API Rate Limiting**: Per-user rate limiting
- **Audit Logging**: All data access logged for security

### GDPR Compliance
- **Right to Access**: Users can export all their data
- **Right to Deletion**: Complete data removal on request
- **Data Portability**: Standardized export format
- **Consent Management**: Granular consent controls