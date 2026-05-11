# Oracle ERP FA ER Model 数据模型说明

> 文档角色：产品经理视角  
> 适用对象：业务用户、产品经理、开发人员、测试人员、数据分析人员  
> 模块范围：Oracle ERP 固定资产 FA 相关客制表、标准表、接口视图及业务数据流

---

## 目录

1. [文档目标](#1-文档目标)
2. [数据模型总览](#2-数据模型总览)
3. [主题域划分](#3-主题域划分)
4. [核心实体总表](#4-核心实体总表)
5. [资产异动 ER Model](#5-资产异动-er-model)
6. [资产处分 / 报废 ER Model](#6-资产处分--报废-er-model)
7. [重大资产 e-Bidding 决标 ER Model](#7-重大资产-e-bidding-决标-er-model)
8. [已除财务账资产再异动 ER Model](#8-已除财务账资产再异动-er-model)
9. [固定资产盘点 ER Model](#9-固定资产盘点-er-model)
10. [关键字段与关系说明](#10-关键字段与关系说明)
11. [跨流程数据流转](#11-跨流程数据流转)
12. [产品与测试关注点](#12-产品与测试关注点)
13. [数据治理建议](#13-数据治理建议)
14. [原始图片引用](#14-原始图片引用)

---

## 1. 文档目标

本文档用于重新整理 Oracle ERP FA 固定资产相关 ER Model，帮助团队从产品和业务视角理解：

- 哪些表承载固定资产关键业务数据。
- 资产异动、资产处分、重大资产决标、资产盘点之间的数据关系。
- 客制表与 Oracle FA 标准表之间如何衔接。
- 核心字段如何支撑流程追踪、状态判断和历史查询。
- 后续需求、开发、测试、报表分析应重点关注哪些数据关系。

---

## 2. 数据模型总览

FA 数据模型可以分为两层：

| 层级 | 说明 | 典型对象 |
|---|---|---|
| 客制业务层 | 保存企业内部申请单、审批状态、决标结果、盘点记录等业务资料 | `MFA_*` 表 |
| Oracle FA 标准层 | 保存正式固定资产账务、报废、分配历史、事务历史等标准资料 | `FA_*` 表 |

整体关系如下：

```mermaid
flowchart LR
    A[客制申请单] --> B[审批/签核]
    B --> C[调用 FA 标准 API]
    C --> D[Oracle FA 标准事务表]
    D --> E[资产分配历史 / 报废记录 / 盘点来源]

    A1[MFA_TRANSACTION_*] --> C
    A2[MFA_RETIREMENT_*] --> C
    A3[MFA_RETRANSF_*] --> C
    A4[MFA_TAKE_STOCK_*] --> E
    A5[MFA_EBID_FINAL_MEMBER] --> A2
```

---

## 3. 主题域划分

| 主题域 | 业务目标 | 主要对象 |
|---|---|---|
| 资产异动 | 管理资产保管人、部门、地点、科目等变化 | `MFA_TRANSACTION_HEADERS_ALL`、`MFA_TRANSACTION_DETAILS_ALL`、`FA_DISTRIBUTION_HISTORY` |
| 资产处分 / 报废 | 管理资产报废申请、执行 Retirement、记录报废结果 | `MFA_RETIREMENT_HEADERS_ALL`、`MFA_RETIREMENT_DETAILS_ALL`、`FA_RETIREMENTS` |
| 重大资产决标 | 管理需 e-Bidding 的资产竞标、厂商、决标结果 | `MFA_BIDDING_ITEM_EDI_V`、`MFA_BIDDING_VENDOR_EDI_V`、`MFA_EBID_FINAL_MEMBER` |
| 已除账资产再异动 | 管理已报废资产的转资、盘盈或二次处理 | `MFA_RETRANSF_HEADERS_ALL`、`MFA_RETRANSF_DETAILS_ALL` |
| 固定资产盘点 | 管理盘点单头、盘点资产明细、盘点结果 | `MFA_TAKE_STOCK_HEADERS_ALL`、`MFA_TAKE_STOCK_ALL` |

---

## 4. 核心实体总表

| 实体 | 类型 | 业务说明 | 核心字段 |
|---|---|---|---|
| `MFA_TRANSACTION_HEADERS_ALL` | 客制表 | 资产异动申请单头 | `DOCNO` |
| `MFA_TRANSACTION_DETAILS_ALL` | 客制表 | 资产异动申请单明细 | `DOCNO`、`DISTRIBUTION_ID`、`TRANSACTION_HEADER_ID` |
| `FA_TRANSACTION_HEADERS` | 标准表 | Oracle FA 事务头 | `TRANSACTION_HEADER_ID` |
| `FA_TRANSFER_DETAILS` | 标准表 | Oracle FA 异动明细 | `TRANSFER_HEADER_ID` |
| `FA_DISTRIBUTION_HISTORY` | 标准表 | 资产分配历史 | `DISTRIBUTION_ID`、`TRANSACTION_HEADER_ID_IN`、`TRANSACTION_HEADER_ID_OUT`、`RETIREMENT_ID` |
| `MFA_RETIREMENT_HEADERS_ALL` | 客制表 | 资产处分申请单头 | `DOCNO`、`BOOK_TYPE_CODE` |
| `MFA_RETIREMENT_DETAILS_ALL` | 客制表 | 资产处分申请单明细 | `DOCNO`、`BOOK_TYPE_CODE`、`ASSET_ID` |
| `FA_RETIREMENTS` | 标准表 | Oracle FA 报废记录 | `RETIREMENT_ID`、`BOOK_TYPE_CODE`、`ASSET_ID` |
| `MFA_BIDDING_ITEM_EDI_V` | 视图 | e-Bidding 竞标资产项 | `BID_NO`、`BIDDING_ITEM_ID`、`ASSET_ID` |
| `MFA_BIDDING_VENDOR_EDI_V` | 视图 | e-Bidding 竞标厂商 | `BID_NO`、`VENDOR_CODE` |
| `MFA_EBID_FINAL_MEMBER` | 客制表 | 决标结果 | `MFA_EBID_DOCNO`、`BID_NO`、`STATUS`、`ORG_ID` |
| `MFA_RETRANSF_HEADERS_ALL` | 客制表 | 已除账资产再异动申请单头 | `DOCNO`、`BOOK_TYPE_CODE` |
| `MFA_RETRANSF_DETAILS_ALL` | 客制表 | 已除账资产再异动申请单明细 | `DOCNO`、`ASSET_ID` |
| `MFA_TAKE_STOCK_HEADERS_ALL` | 客制表 | 资产盘点单头 | `STOCK_HEADER_ID`、`BOOK_TYPE_CODE`、`PERIOD_NAME`、`SIGN_NO` |
| `MFA_TAKE_STOCK_ALL` | 客制表 | 资产盘点明细 | `STOCK_ID`、`STOCK_HEADER_ID`、`ASSET_ID`、`PERIOD_NAME` |

---

## 5. 资产异动 ER Model

### 5.1 业务含义

资产异动用于记录资产从一个保管人、部门、地点或科目转移到另一个保管人、部门、地点或科目的过程。

从数据角度看，该流程分为两段：

1. 客制申请单记录：保存用户提交的资产异动申请。
2. Oracle FA 标准事务记录：审批通过后由程序调用标准 API，写入标准资产异动与分配历史。

### 5.2 逻辑 ER 图

```mermaid
erDiagram
    MFA_TRANSACTION_HEADERS_ALL ||--o{ MFA_TRANSACTION_DETAILS_ALL : "DOCNO"
    MFA_TRANSACTION_DETAILS_ALL }o--|| FA_DISTRIBUTION_HISTORY : "DISTRIBUTION_ID"
    MFA_TRANSACTION_DETAILS_ALL }o--|| FA_TRANSACTION_HEADERS : "TRANSACTION_HEADER_ID"
    FA_TRANSACTION_HEADERS ||--o{ FA_TRANSFER_DETAILS : "TRANSFER_HEADER_ID"
    FA_TRANSACTION_HEADERS ||--o{ FA_DISTRIBUTION_HISTORY : "TRANSACTION_HEADER_ID_IN/OUT"

    MFA_TRANSACTION_HEADERS_ALL {
        varchar2 DOCNO "异动申请单号"
    }
    MFA_TRANSACTION_DETAILS_ALL {
        varchar2 DOCNO "关联申请单号"
        number DISTRIBUTION_ID "资产分配ID"
        number TRANSACTION_HEADER_ID "FA事务头ID"
    }
    FA_TRANSACTION_HEADERS {
        number TRANSACTION_HEADER_ID "FA标准事务头ID"
    }
    FA_TRANSFER_DETAILS {
        number TRANSFER_HEADER_ID "异动事务头ID"
    }
    FA_DISTRIBUTION_HISTORY {
        number DISTRIBUTION_ID "资产分配历史ID"
        number TRANSACTION_HEADER_ID_IN "调入事务ID"
        number TRANSACTION_HEADER_ID_OUT "调出事务ID"
    }
```

### 5.3 实体说明

| 表名 | 说明 | 关键字段 |
|---|---|---|
| `MFA_TRANSACTION_HEADERS_ALL` | 异动申请单头信息 | `DOCNO` |
| `MFA_TRANSACTION_DETAILS_ALL` | 异动申请单明细信息 | `DOCNO`、`DISTRIBUTION_ID`、`TRANSACTION_HEADER_ID` |
| `FA_TRANSACTION_HEADERS` | Oracle FA 标准事务头 | `TRANSACTION_HEADER_ID` |
| `FA_TRANSFER_DETAILS` | Oracle FA 标准异动明细 | `TRANSFER_HEADER_ID` |
| `FA_DISTRIBUTION_HISTORY` | 资产分配历史 | `DISTRIBUTION_ID`、`TRANSACTION_HEADER_ID_IN`、`TRANSACTION_HEADER_ID_OUT` |

### 5.4 数据流转

| 步骤 | 数据动作 |
|---|---|
| 1 | 用户在 OA / Form 填写资产异动申请 |
| 2 | 数据写入 `MFA_TRANSACTION_HEADERS_ALL` 和 `MFA_TRANSACTION_DETAILS_ALL` |
| 3 | Manager 审批通过 |
| 4 | 后台读取明细表中的 `DISTRIBUTION_ID` |
| 5 | 程序调用 `FA_TRANSFER_PUB.DO_TRANSFER` 或封装 API |
| 6 | API 写入 `FA_TRANSACTION_HEADERS`、`FA_TRANSFER_DETAILS` |
| 7 | 系统更新 `FA_DISTRIBUTION_HISTORY`，形成资产分配历史 |

---

## 6. 资产处分 / 报废 ER Model

### 6.1 业务含义

资产处分用于处理资产报废、退役、出售、盘亏等业务。客制申请单审批通过后，会计或系统执行 Oracle FA Retirement，正式在财务账中记录资产报废。

### 6.2 逻辑 ER 图

```mermaid
erDiagram
    MFA_RETIREMENT_HEADERS_ALL ||--o{ MFA_RETIREMENT_DETAILS_ALL : "DOCNO"
    MFA_RETIREMENT_DETAILS_ALL }o--|| FA_RETIREMENTS : "ASSET_ID + BOOK_TYPE_CODE"
    FA_RETIREMENTS ||--o{ FA_DISTRIBUTION_HISTORY : "RETIREMENT_ID"

    MFA_RETIREMENT_HEADERS_ALL {
        varchar2 DOCNO "处分申请单号"
        varchar2 BOOK_TYPE_CODE "账簿类型"
    }
    MFA_RETIREMENT_DETAILS_ALL {
        varchar2 DOCNO "关联处分单号"
        varchar2 BOOK_TYPE_CODE "账簿类型"
        number ASSET_ID "资产ID"
    }
    FA_RETIREMENTS {
        number RETIREMENT_ID "报废ID"
        varchar2 BOOK_TYPE_CODE "账簿类型"
        number ASSET_ID "资产ID"
    }
    FA_DISTRIBUTION_HISTORY {
        number DISTRIBUTION_ID "资产分配历史ID"
        number RETIREMENT_ID "报废ID"
    }
```

### 6.3 实体说明

| 表名 | 说明 | 关键字段 |
|---|---|---|
| `MFA_RETIREMENT_HEADERS_ALL` | 处分申请单头信息 | `DOCNO`、`BOOK_TYPE_CODE` |
| `MFA_RETIREMENT_DETAILS_ALL` | 处分申请单明细信息 | `DOCNO`、`BOOK_TYPE_CODE`、`ASSET_ID` |
| `FA_RETIREMENTS` | Oracle FA 标准报废记录 | `RETIREMENT_ID`、`BOOK_TYPE_CODE`、`ASSET_ID`、`TRANSACTION_HEADER_ID_IN` |
| `FA_DISTRIBUTION_HISTORY` | 资产分配历史 | `DISTRIBUTION_ID`、`RETIREMENT_ID`、`TRANSACTION_HEADER_ID_IN/OUT` |

### 6.4 数据流转

| 阶段 | 步骤 | 数据动作 |
|---|---:|---|
| 申请 | 1 | 用户填写处分申请单 |
| 申请 | 2 | 写入 `MFA_RETIREMENT_HEADERS_ALL` 和 `MFA_RETIREMENT_DETAILS_ALL` |
| 审批 | 3 | Manager 审批处分申请 |
| 执行 | 4 | 会计或系统执行 Oracle FA Retirement |
| 入账 | 5 | 写入 `FA_RETIREMENTS` |
| 历史 | 6 | 通过 `RETIREMENT_ID` 更新或关联 `FA_DISTRIBUTION_HISTORY` |

---

## 7. 重大资产 e-Bidding 决标 ER Model

### 7.1 业务含义

当资产处分涉及高价值资产或需要变卖时，资产需要进入 e-Bidding 竞标流程。竞标完成后，Buyer 录入决标结果；决标通过后，才继续走资产报废或处置。

### 7.2 逻辑 ER 图

```mermaid
erDiagram
    MFA_RETIREMENT_DETAILS_ALL }o--o{ MFA_BIDDING_ITEM_EDI_V : "ASSET_ID"
    MFA_BIDDING_ITEM_EDI_V ||--o{ MFA_BIDDING_VENDOR_EDI_V : "BID_NO"
    MFA_BIDDING_ITEM_EDI_V ||--o{ MFA_EBID_FINAL_MEMBER : "BID_NO"
    MFA_BIDDING_VENDOR_EDI_V ||--o{ MFA_EBID_FINAL_MEMBER : "BID_NO"

    MFA_BIDDING_ITEM_EDI_V {
        varchar2 BID_NO "竞标编号"
        number BIDDING_ITEM_ID "竞标项ID"
        number ASSET_ID "资产ID"
    }
    MFA_BIDDING_VENDOR_EDI_V {
        varchar2 BID_NO "竞标编号"
        varchar2 VENDOR_CODE "供应商代码"
    }
    MFA_EBID_FINAL_MEMBER {
        varchar2 MFA_EBID_DOCNO "决标单号"
        varchar2 BID_NO "竞标编号"
        varchar2 STATUS "决标状态"
        number ORG_ID "组织ID"
    }
```

### 7.3 实体说明

| 表/视图 | 说明 | 关键字段 |
|---|---|---|
| `MFA_BIDDING_ITEM_EDI_V` | e-Bidding 竞标资产项视图 | `BID_NO`、`BIDDING_ITEM_ID`、`ASSET_ID` |
| `MFA_BIDDING_VENDOR_EDI_V` | e-Bidding 竞标厂商视图 | `BID_NO`、`VENDOR_CODE` |
| `MFA_EBID_FINAL_MEMBER` | 决标结果表 | `MFA_EBID_DOCNO`、`STATUS`、`BID_NO`、`ORG_ID` |

### 7.4 数据流转

| 步骤 | 数据动作 |
|---|---|
| 1 | 处分申请明细中的待变卖资产进入 e-Bidding |
| 2 | e-Bidding 生成竞标编号 `BID_NO` |
| 3 | 竞标资产项进入 `MFA_BIDDING_ITEM_EDI_V` |
| 4 | 参与厂商进入 `MFA_BIDDING_VENDOR_EDI_V` |
| 5 | Buyer 录入决标结果 |
| 6 | 决标结果写入 `MFA_EBID_FINAL_MEMBER` |
| 7 | 决标状态通过后，资产回到处分 / 报废流程 |

---

## 8. 已除财务账资产再异动 ER Model

### 8.1 业务含义

部分资产已经从财务账报废，但实物仍可能需要管理，例如转资、盘盈、二次处置等。此时通过再异动申请单记录后续业务处理。

### 8.2 逻辑 ER 图

```mermaid
erDiagram
    MFA_RETRANSF_HEADERS_ALL ||--o{ MFA_RETRANSF_DETAILS_ALL : "DOCNO"
    MFA_RETRANSF_DETAILS_ALL }o--|| FA_DISTRIBUTION_HISTORY : "ASSET_ID / transaction"

    MFA_RETRANSF_HEADERS_ALL {
        varchar2 DOCNO "再异动申请单号"
        varchar2 BOOK_TYPE_CODE "账簿类型"
    }
    MFA_RETRANSF_DETAILS_ALL {
        varchar2 DOCNO "关联再异动申请单号"
        number ASSET_ID "资产ID"
    }
    FA_DISTRIBUTION_HISTORY {
        number DISTRIBUTION_ID "资产分配历史ID"
    }
```

### 8.3 实体说明

| 表名 | 说明 | 关键字段 |
|---|---|---|
| `MFA_RETRANSF_HEADERS_ALL` | 已报废资产再异动申请单头 | `DOCNO`、`BOOK_TYPE_CODE` |
| `MFA_RETRANSF_DETAILS_ALL` | 已报废资产再异动申请单明细 | `DOCNO`、`ASSET_ID` |
| `FA_DISTRIBUTION_HISTORY` | 资产分配历史 | `DISTRIBUTION_ID`、`TRANSACTION_HEADER_ID_IN/OUT` |

---

## 9. 固定资产盘点 ER Model

### 9.1 业务含义

固定资产盘点用于在指定盘点期间生成资产清单，并记录每笔资产的盘点状态、实际位置、保管人、差异结果等信息。

### 9.2 逻辑 ER 图

```mermaid
erDiagram
    MFA_TAKE_STOCK_HEADERS_ALL ||--o{ MFA_TAKE_STOCK_ALL : "STOCK_HEADER_ID"
    MFA_TAKE_STOCK_HEADERS_ALL ||--o{ MFA_TAKE_STOCK_ALL : "PERIOD_NAME"

    MFA_TAKE_STOCK_HEADERS_ALL {
        number STOCK_HEADER_ID "盘点单头ID"
        varchar2 BOOK_TYPE_CODE "账簿类型"
        varchar2 PERIOD_NAME "盘点期间"
        varchar2 SIGN_NO "签核单号"
    }
    MFA_TAKE_STOCK_ALL {
        number STOCK_ID "盘点明细ID"
        number STOCK_HEADER_ID "关联盘点单头ID"
        number ASSET_ID "资产ID"
        varchar2 PERIOD_NAME "盘点期间"
        varchar2 SIGN_NO "签核单号"
    }
```

### 9.3 实体说明

| 表名 | 说明 | 关键字段 |
|---|---|---|
| `MFA_TAKE_STOCK_HEADERS_ALL` | 盘点单头表，记录一次盘点活动的头部信息 | `STOCK_HEADER_ID`、`BOOK_TYPE_CODE`、`PERIOD_NAME`、`SIGN_NO` |
| `MFA_TAKE_STOCK_ALL` | 盘点明细表，记录本次盘点活动中的每一笔资产 | `STOCK_ID`、`STOCK_HEADER_ID`、`ASSET_ID`、`PERIOD_NAME`、`SIGN_NO` |

### 9.4 数据流转

| 步骤 | 对应流程 | 数据动作 |
|---|---|---|
| 1 | 设定盘点期间 | 创建盘点单头，写入 `MFA_TAKE_STOCK_HEADERS_ALL` |
| 2 | 产生初始查询 | 为每个资产生成盘点记录，写入 `MFA_TAKE_STOCK_ALL` |
| 3 | 属性导入盘点 | 更新 `MFA_TAKE_STOCK_ALL` 中的盘点结果状态 |
| 4 | 状态查询 / 报表输出 | 读取盘点头表与明细表输出查询和报表 |

---

## 10. 关键字段与关系说明

| 字段 | 所属对象 | 产品含义 | 关系价值 |
|---|---|---|---|
| `DOCNO` | 多数客制申请表 | 单据编号 | 串联头表与明细表，是业务单据追踪入口 |
| `ASSET_ID` | 明细表 / 标准表 | 资产唯一 ID | 串联资产、处分、盘点、竞标等流程 |
| `BOOK_TYPE_CODE` | 资产账簿相关表 | 账簿类型 | 区分不同公司或会计账簿下的资产数据 |
| `DISTRIBUTION_ID` | 分配历史 / 异动明细 | 资产分配 ID | 追踪资产分配历史 |
| `TRANSACTION_HEADER_ID` | 标准 FA 事务表 | FA 标准事务头 ID | 从客制流程追踪到标准 FA 事务 |
| `RETIREMENT_ID` | 报废表 / 分配历史 | 报废事件 ID | 串联报废记录和资产分配历史 |
| `BID_NO` | e-Bidding 相关视图 | 竞标编号 | 串联竞标资产、厂商和决标结果 |
| `STOCK_HEADER_ID` | 盘点表 | 盘点单头 ID | 串联一次盘点活动和资产明细 |
| `PERIOD_NAME` | 盘点表 | 盘点期间 | 用于盘点周期查询和报表分析 |

---

## 11. 跨流程数据流转

```mermaid
flowchart TD
    A[资产主数据 ASSET_ID] --> B[资产异动申请]
    B --> C[FA Transfer]
    C --> D[FA_DISTRIBUTION_HISTORY]

    A --> E[资产处分申请]
    E --> F{是否需要 e-Bidding}
    F -->|是| G[e-Bidding 竞标/决标]
    G --> H[决标结果]
    F -->|否| I[FA Retirement]
    H --> I
    I --> J[FA_RETIREMENTS]
    J --> D

    A --> K[固定资产盘点]
    K --> L[盘点结果]
    L --> M{差异处理}
    M -->|保管人/地点不符| B
    M -->|盘亏/报废| E
    M -->|已除账再处理| N[再异动申请]
    N --> D
```

---

## 12. 产品与测试关注点

### 12.1 资产异动

- 一张异动申请是否可以包含多笔资产明细。
- `DOCNO` 是否能稳定串联头表和明细表。
- 异动执行后是否可以通过 `DISTRIBUTION_ID` 和 `TRANSACTION_HEADER_ID` 追踪到标准 FA 表。
- 异动失败时是否保留客制申请单与错误信息。

### 12.2 资产处分 / 报废

- 处分申请明细中的 `ASSET_ID` 是否与 FA 标准资产一致。
- 执行 Retirement 后是否生成 `RETIREMENT_ID`。
- `RETIREMENT_ID` 是否正确回写或关联到 `FA_DISTRIBUTION_HISTORY`。
- 同一资产是否存在重复处分风险。

### 12.3 e-Bidding 决标

- `BID_NO` 是否能同时串联竞标资产和竞标厂商。
- 决标状态 `STATUS` 是否能明确区分未决标、已通过、已作废等状态。
- 决标通过后是否正确进入报废流程。
- 决标作废后资产是否能释放并重新处理。

### 12.4 固定资产盘点

- `STOCK_HEADER_ID` 与 `MFA_TAKE_STOCK_ALL` 明细是否完整关联。
- 同一盘点期间是否存在重复生成资产明细的风险。
- 盘点结果是否能追溯到具体资产、保管人、期间和签核单号。
- 盘点异常是否能触发异动、处分、再异动等后续流程。

---

## 13. 数据治理建议

| 治理方向 | 建议 |
|---|---|
| 主键与唯一性 | 明确 `DOCNO`、`STOCK_HEADER_ID`、`STOCK_ID` 等主键和唯一规则 |
| 状态字典 | 为申请、审批、竞标、报废、盘点状态建立统一 Lookup |
| 跨表追踪 | 建立从客制申请单到 FA 标准事务表的追踪字段清单 |
| 数据质量 | 定期检查头表无明细、明细无头表、资产重复处理等异常 |
| 报表口径 | 统一资产异动、报废、盘点差异、竞标结果的查询口径 |
| 文档维护 | 表结构变更时同步更新 ER Model 和字段字典 |

---

## 14. 原始图片引用

原始文档中包含以下图片引用。如需在仓库中显示原始图，请一并提交对应 `assets` 目录。

| 图片说明 | 原始路径 |
|---|---|
| 固定资产异动概览图 | `assets/image-20260421110734068.png` |
| 固定资产异动 ER 图 | `assets/固定资产异动-ER.png` |
| 固定资产异动表间关联 | `assets/固定资产异动-表间关联.png` |
| 固定资产处分概览图 | `assets/image-20260421112755289.png` |
| 固定资产处分数据流向图 | `assets/固定资产处分（报废）-数据流向图.png` |
| 固定资产处分表间关联 | `assets/固定资产处分（报废）-表间关联关系.png` |
| 固定资产盘点概览图 | `assets/image-20260421133109764.png` |
| 固定资产盘点数据流向图 | `assets/固定资产盘点-数据流向图.png` |
| 固定资产盘点表间关联 | `assets/固定资产盘点-表间关联关系.png` |
