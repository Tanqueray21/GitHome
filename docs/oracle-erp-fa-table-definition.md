# Oracle ERP FA 表定义文档

> 本文档由原始 Oracle ERP FA 表定义整理而成：已生成顶部目录链接，并在各 `CREATE TABLE` 字段后补充中文注释。

## 目录

1. [表 MFA_TRANSACTION_HEADERS_ALL - 资产异动申请单主表](#mfa-transaction-headers-all)
2. [表 MFA_TRANSACTION_DETAILS_ALL - 资产异动申请单明细表](#mfa-transaction-details-all)
3. [表 MFA_RETIREMENT_HEADERS_ALL - 资产处分申请单主表](#mfa-retirement-headers-all)
4. [表 MFA_ASSIGNED_DETAILS_ALL - 资产保管人或保管部门异常资料表](#mfa-assigned-details-all)
5. [表 MFA_ASSETS_SFCS_ALL - MDS资产资料表](#mfa-assets-sfcs-all)
6. [表 MFA_EBID_FINAL_MEMBER - 决标单资料表](#mfa-ebid-final-member)
7. [表 MFA_RETIREMENT_HEADERS_ALL - 资产处分申请单主表（文件中重复定义）](#mfa-retirement-headers-all-2)
8. [表 MFA_TAKE_STOCK_PERIODS_ALL - 盘点期间设定表](#mfa-take-stock-periods-all)
9. [表 MFA_TAKE_STOCK_HEADERS_ALL - 资产盘点单据资料主表](#mfa-take-stock-headers-all)
10. [表 MFA_RETRANSF_HEADERS_ALL - 已除财务帐资产异动申请单主表](#mfa-retransf-headers-all)
11. [表 MFA_RETRANSF_DETAILS_ALL - 已除财务帐资产异动申请单明细表](#mfa-retransf-details-all)
12. [表 MFA_TAKE_STOCK_ALL - 资产盘点资产资料表](#mfa-take-stock-all)
13. [视图 MFA_RETIRED_EBIDDING_V - 已除财务帐需 eBidding 资产明细表](#mfa-retired-ebidding-v)
14. [视图 MFA_RETIRED_LIST_V - 已除财务帐待处置资产明细表](#mfa-retired-list-v)
15. [视图 MFA_RETIREMENT_SIGN_V - 资产处分申请单签核明细表](#mfa-retirement-sign-v)
16. [视图 MFA_ASSET_CHECK_V - 资产盘点资产资料源](#mfa-asset-check-v)

---

## 1. 表 MFA_TRANSACTION_HEADERS_ALL - 资产异动申请单主表
<a id="mfa-transaction-headers-all"></a>

```sql
-- Create table
--资产异动申请单主表
create table FA.MFA_TRANSACTION_HEADERS_ALL
(
    DOCNO               VARCHAR2(15) not null, --单据编号（但是没有PK）
    BOOK_TYPE_CODE      VARCHAR2(15),--资产账簿类型
    AP_EMPNO            VARCHAR2(6),--申请人工号
    AP_DATE             DATE,--申请日期
    AP_DEPTNO           VARCHAR2(10),--申请部门
    DESCRIPTION         VARCHAR2(2000),--备注、描述
    VERSION             NUMBER,--版本
    STATUS              VARCHAR2(2),--状态（草稿、送审、核准、驳回）
    APPROVAL_DATE       DATE,--审批完成日期
    CREATED_BY          NUMBER(15),--创建人用户ID
    CREATION_DATE       DATE,--创建日期
    LAST_UPDATE_LOGIN   NUMBER(15),--最后登录
    LAST_UPDATED_BY     NUMBER(15),--最后更新人
    LAST_UPDATE_DATE    DATE,--最后更新日期
    LAST_MODIFY_DATE    DATE,--最后修改日期
    DOC_ROLE            VARCHAR2(320),--单据角色
    DOC_PROXY_ROLE      VARCHAR2(320),--代理角色
    DOC_AG_ROLE         VARCHAR2(320),--授权/代理组角色
    COMMENTS            VARCHAR2(4000),--审批备注，意见
    PRIORITY            VARCHAR2(20),--优先级
    CLASSIFIED          VARCHAR2(20),--加密/分类
    APPROVE_STATUS_CODE VARCHAR2(25),--审批状态代码
    DOCUMENT_CODE       VARCHAR2(35),--单据类型代码
    WF_ITEM_TYPE        VARCHAR2(8),--工作流项目类型
    WF_ITEM_KEY         VARCHAR2(240),--工作流项目键值
    SIGN_TYPE           VARCHAR2(10),--签核类型
    AP_TYPE             VARCHAR2(10),--申请类型
    DEPTNO_N            VARCHAR2(12),--新部门编号
    DEPTNO_O            VARCHAR2(12),--原部门编号
    EMPNO_N             VARCHAR2(12),--新员工/新保管人工号
    EMPNO_O             VARCHAR2(12)--原员工/原保管人工号
)
    tablespace APPS_TS_TX_DATA--存放表空间
    pctfree 10
    initrans 1
    maxtrans 255
    storage
(
    initial
    128K
    next
    128K
    minextents
    1
    maxextents
    unlimited
    pctincrease
    0
);
-- Create/Recreate indexes 

--创建索引 MFA_TRANSACTION_HEADERS_N1 基于DOCNO 
create index FA.MFA_TRANSACTION_HEADERS_N1 on FA.MFA_TRANSACTION_HEADERS_ALL (DOCNO DESC)
    tablespace FAX
    pctfree 10
    initrans 2
    maxtrans 255
    storage
    (
    initial 40K
    next 40K
    minextents 1
    maxextents 505
    pctincrease 0
    );
-- Grant/Revoke object privileges 
--授权给apps用户权限
grant select, insert, update, delete, references, alter, index on FA.MFA_TRANSACTION_HEADERS_ALL to APPS with grant option;

/*==================================================================================*/

```

[返回目录](#目录)

---

## 2. 表 MFA_TRANSACTION_DETAILS_ALL - 资产异动申请单明细表
<a id="mfa-transaction-details-all"></a>

```sql
-- Create table
--资产异动申请单明细表
create table FA.MFA_TRANSACTION_DETAILS_ALL
(
    LINE                  NUMBER(15),--明细行号
    ASSET_ID              NUMBER(15),--资产ID
    DOCNO                 VARCHAR2(15),--单据编号
    CODE_COMBINATION_ID_O NUMBER(15),--原会计科目组合ID
    CODE_COMBINATION_ID_N NUMBER(15),--新会计科目组合ID
    DEPTNO_N              VARCHAR2(10),--新部门
    EMPNO_O               VARCHAR2(10),--原保管人
    EMPNO_N               VARCHAR2(10),--新保管人
    LOCATION_O            VARCHAR2(50),--原保管地
    LOCATION_N            VARCHAR2(50),--新保管地
    TRANSACTION_HEADER_ID NUMBER(15),--固定资产交易ID
    DISTRIBUTION_ID       NUMBER(15),--资产分配ID
    DESCRIPTION           VARCHAR2(100),--明细说明
    CREATED_BY            NUMBER(15),--创建人ID
    CREATION_DATE         DATE,--创建日期
    LAST_UPDATE_LOGIN     NUMBER(15),--最后更新登录ID
    LAST_UPDATED_BY       NUMBER(15),--最后更新人ID
    LAST_UPDATE_DATE      DATE,--最后更新日期
    DEPTNO_O              VARCHAR2(32),--旧部门
    COST                  NUMBER,--成本金额
    MDEPT_REMARK          VARCHAR2(150)--部门备注
)
    tablespace APPS_TS_TX_DATA
    pctfree 10
    initrans 1
    maxtrans 255
    storage
(
    initial
    128K
    next
    128K
    minextents
    1
    maxextents
    unlimited
    pctincrease
    0
);
-- Add comments to the columns 
comment on column FA.MFA_TRANSACTION_DETAILS_ALL.MDEPT_REMARK
    is '部门备注说明';
-- Grant/Revoke object privileges 
grant select, insert, update, delete, references, alter, index on FA.MFA_TRANSACTION_DETAILS_ALL to APPS with grant option;


/*==================================================================================*/

```

[返回目录](#目录)

---

## 3. 表 MFA_RETIREMENT_HEADERS_ALL - 资产处分申请单主表
<a id="mfa-retirement-headers-all"></a>

```sql
-- Create table
--资产处分申请单主表
create table FA.MFA_RETIREMENT_HEADERS_ALL
(
    DOCNO             VARCHAR2(20),--单据编号
    BOOK_TYPE_CODE    VARCHAR2(15) not null,--资产账簿
    STATUS            VARCHAR2(5),--单据状态
    APPROVAL_DATE     DATE,--审批日期
    APPLY_REASON1     VARCHAR2(120),--申请原因1
    APPLY_REASON2     VARCHAR2(2000),--申请原因2
    SALES_CURRENCY    VARCHAR2(10),--销售币种
    APPLY_DATE        DATE,--申请日期
    APPLY_EMPNO       VARCHAR2(10),--申请人工号
    RFQ_FLAG          VARCHAR2(10),--是否需要询价 / RFQ 标识
    BUYER_ID          NUMBER,--采购员ID
    CREATED_BY        NUMBER(15),--创建人ID
    CREATION_DATE     DATE,--创建日期
    LAST_UPDATE_DATE  DATE         not null,--最后更新日期
    LAST_UPDATED_BY   NUMBER(15)   not null,--最后更新人ID
    LAST_UPDATE_LOGIN NUMBER(15),--最后更新登录ID
    ATTRIBUTE1        VARCHAR2(150),--扩展字段1
    ATTRIBUTE2        VARCHAR2(150),--扩展字段2
    ATTRIBUTE3        VARCHAR2(150),--扩展字段3
    ATTRIBUTE4        VARCHAR2(150),--扩展字段4
    ATTRIBUTE5        VARCHAR2(150),--扩展字段5
    ATTRIBUTE6        VARCHAR2(150),--扩展字段6
    ATTRIBUTE7        VARCHAR2(150),--扩展字段7
    ATTRIBUTE8        VARCHAR2(150),--扩展字段8
    ATTRIBUTE9        VARCHAR2(150),--扩展字段9
    ATTRIBUTE10       VARCHAR2(150),--扩展字段10
    ATTRIBUTE11       VARCHAR2(150),--扩展字段11
    ATTRIBUTE12       VARCHAR2(150),--扩展字段12
    ATTRIBUTE13       VARCHAR2(150),--扩展字段13
    ATTRIBUTE14       VARCHAR2(150),--扩展字段14
    ATTRIBUTE15       VARCHAR2(150)--扩展字段15
)
    tablespace APPS_TS_TX_DATA
    pctfree 10
    initrans 1
    maxtrans 255
    storage
(
    initial
    128K
    next
    128K
    minextents
    1
    maxextents
    unlimited
    pctincrease
    0
);
-- Create/Recreate indexes 
create index FA.MFA_RETIREMENT_HEADERS_ALL_N1 on FA.MFA_RETIREMENT_HEADERS_ALL (DOCNO)
    tablespace FAX
    pctfree 10
    initrans 2
    maxtrans 255
    storage
    (
    initial 40K
    next 40K
    minextents 1
    maxextents 505
    pctincrease 0
    );
-- Grant/Revoke object privileges 
grant select, insert, update, delete, references, alter, index on FA.MFA_RETIREMENT_HEADERS_ALL to APPS with grant option;



/*==================================================================================*/

```

[返回目录](#目录)

---

## 4. 表 MFA_ASSIGNED_DETAILS_ALL - 资产保管人或保管部门异常资料表
<a id="mfa-assigned-details-all"></a>

```sql
-- Create table
--资产保管人或保管部门异常资料表
create table FA.MFA_ASSIGNED_DETAILS_ALL
(
    ASSET_NUMBER  VARCHAR2(15),--资产编号
    DESCRIPTION   VARCHAR2(80),--资产说明
    DEPTNAME      VARCHAR2(80),--部门名称
    EMPNAME       VARCHAR2(60),--员工名称
    BOSSNAME      VARCHAR2(40),--主管姓名
    SITE          VARCHAR2(8),--地点
    PS_DEPTNO     VARCHAR2(10),--PS系统编号
    REASON        VARCHAR2(60),--指派原因
    ASSISTANTNAME VARCHAR2(40),--助理姓名
    SEQ           NUMBER--序号
)
    tablespace APPS_TS_TX_DATA
    pctfree 10
    initrans 1
    maxtrans 255
    storage
(
    initial
    128K
    next
    128K
    minextents
    1
    maxextents
    unlimited
    pctincrease
    0
);
-- Grant/Revoke object privileges 
grant select, insert, update, delete, references, alter, index on FA.MFA_ASSIGNED_DETAILS_ALL to APPS with grant option;


/*==================================================================================*/

```

[返回目录](#目录)

---

## 5. 表 MFA_ASSETS_SFCS_ALL - MDS资产资料表
<a id="mfa-assets-sfcs-all"></a>

```sql
-- Create table
--MDS资产资料表
create table FA.MFA_ASSETS_SFCS_ALL
(
    ASSET_NUMBER            VARCHAR2(15),--资产编号
    ADESCRIPTION            VARCHAR2(80),--资产描述
    UNITS                   NUMBER,--数量
    INVOICE                 VARCHAR2(50),--发票号
    END_DAN                 VARCHAR2(150),--验收单
    COST                    NUMBER,--当前成本
    ORIGINAL_COST           NUMBER,--原始成本
    DPIS                    DATE,--启用日期/入账日期
    DATE_EFFECTIVE          DATE,--生效日期
    SEGMENT2                VARCHAR2(25),--类别段
    MEANING                 VARCHAR2(2000),--LookUp含义
    EMPNO                   VARCHAR2(30),--员工编号
    NAME                    VARCHAR2(2000),--员工名称
    LOCATION                VARCHAR2(240),--地点
    RETIREMENT_PENDING_FLAG VARCHAR2(3),--是否报废
    DEPRECIATE_FLAG         VARCHAR2(3),--是否折旧
    SEGMENT1                VARCHAR2(30),--段值1/资产关键字段
    DESCRIPTION             VARCHAR2(240),--说明
    CATEGORY_TYPE           VARCHAR2(30),--资产类别类型
    CATEGORY_DESC           VARCHAR2(40),--资产类别说明
    ATTRIBUTE10             VARCHAR2(150),--扩展字段10
    ATTRIBUTE11             VARCHAR2(150),--扩展字段11
    ATTRIBUTE14             VARCHAR2(150),--扩展字段14
    ATTRIBUTE15             VARCHAR2(150),--扩展字段15
    ATTRIBUTE16             VARCHAR2(150),--扩展字段16
    ATTRIBUTE17             VARCHAR2(150),--扩展字段17
    ATTRIBUTE18             VARCHAR2(150),--扩展字段18
    ATTRIBUTE19             VARCHAR2(150),--扩展字段19
    LAST_UPDATED_BY         VARCHAR2(20),--最后更新人ID
    LAST_UPDATED_DATE       DATE,--最后更新日期
    NET_COST                NUMBER,--净值
    PO_NO                   VARCHAR2(20),--采购订单号
    PAY_NO                  VARCHAR2(60),--付款单号
    FETCH_DATE              DATE,--抓取日期
    IMPORT_DATE             DATE,--导入日期
    DISWATCH_DATE           DATE,--派发日期
    MONITOR_TYPE            VARCHAR2(20),--监控类型
    MODEL_NUMBER            VARCHAR2(40)--型号
)
    tablespace APPS_TS_TX_DATA
    pctfree 10
    initrans 1
    maxtrans 255
    storage
(
    initial
    128K
    next
    128K
    minextents
    1
    maxextents
    unlimited
    pctincrease
    0
);
-- Grant/Revoke object privileges 
grant select, insert, update, delete, references, alter, index on FA.MFA_ASSETS_SFCS_ALL to APPS with grant option;



```

[返回目录](#目录)

---

## 6. 表 MFA_EBID_FINAL_MEMBER - 决标单资料表
<a id="mfa-ebid-final-member"></a>

```sql
/*==================================================================================*/
-- Create table
--
create table FA.MFA_EBID_FINAL_MEMBER
(
    MFA_EBID_DOCNO    VARCHAR2(20) not null,--eBidding决标单号
    BID_NO            VARCHAR2(80),--投标/竞标编号
    STATUS            VARCHAR2(20),--决标单状态
    HANDLE_DATE       DATE,--处理日期
    HANDLER           VARCHAR2(20),--处理人工号/账号
    HANDLE_DEPTNO     VARCHAR2(20),--处理部门编号
    MEMBERS           VARCHAR2(300),--决标成员
    HANDLE_RESULT     VARCHAR2(300),--处理结果
    REMARK            VARCHAR2(300),--备注
    CREATION_DATE     DATE,--创建日期
    CREATED_BY        NUMBER,--创建人ID
    LAST_UPDATE_DATE  DATE,--最后更新日期
    LAST_UPDATED_BY   NUMBER,--最后更新人ID
    LAST_UPDATE_LOGIN NUMBER,--最后更新登录ID
    DOCUMENT_CODE     VARCHAR2(20),--决标单据类型代码
    APPROVAL_DATE     DATE,--审批完成日期
    ORG_ID            NUMBER,--组织ID
    GET_AMOUNT        NUMBER--取得金额
)
    tablespace APPS_TS_TX_DATA
    pctfree 10
    initrans 1
    maxtrans 255
    storage
(
    initial
    128K
    next
    128K
    minextents
    1
    maxextents
    unlimited
    pctincrease
    0
);
-- Create/Recreate primary, unique and foreign key constraints 
alter table FA.MFA_EBID_FINAL_MEMBER
    add constraint MFA_EBID_DOCNO_PK primary key (MFA_EBID_DOCNO)
        using index
            tablespace APPS_TS_TX_DATA
            pctfree 10
            initrans 2
            maxtrans 255
            storage
            (
            initial 128K
            next 128K
            minextents 1
            maxextents unlimited
            pctincrease 0
            );
-- Grant/Revoke object privileges 
grant select, insert, update, delete, references, alter, index on FA.MFA_EBID_FINAL_MEMBER to APPS with grant option;

```

[返回目录](#目录)

---

## 7. 表 MFA_RETIREMENT_HEADERS_ALL - 资产处分申请单主表（文件中重复定义）
<a id="mfa-retirement-headers-all-2"></a>

```sql
/*==================================================================================*/
-- Create table
create table FA.MFA_RETIREMENT_HEADERS_ALL
(
    DOCNO             VARCHAR2(20),--单据编号
    BOOK_TYPE_CODE    VARCHAR2(15) not null,--资产账簿类型
    STATUS            VARCHAR2(5),--资产处分申请单状态
    APPROVAL_DATE     DATE,--审批完成日期
    APPLY_REASON1     VARCHAR2(120),--申请原因类别
    APPLY_REASON2     VARCHAR2(2000),--申请原因详细说明
    SALES_CURRENCY    VARCHAR2(10),--销售币种
    APPLY_DATE        DATE,--申请日期
    APPLY_EMPNO       VARCHAR2(10),--申请人员工号
    RFQ_FLAG          VARCHAR2(10),--是否询价/RFQ标识
    BUYER_ID          NUMBER,--采购员ID
    CREATED_BY        NUMBER(15),--创建人ID
    CREATION_DATE     DATE,--创建日期
    LAST_UPDATE_DATE  DATE         not null,--最后更新日期
    LAST_UPDATED_BY   NUMBER(15)   not null,--最后更新人ID
    LAST_UPDATE_LOGIN NUMBER(15),--最后更新登录ID
    ATTRIBUTE1        VARCHAR2(150),--扩展字段1
    ATTRIBUTE2        VARCHAR2(150),--扩展字段2
    ATTRIBUTE3        VARCHAR2(150),--扩展字段3
    ATTRIBUTE4        VARCHAR2(150),--扩展字段4
    ATTRIBUTE5        VARCHAR2(150),--扩展字段5
    ATTRIBUTE6        VARCHAR2(150),--扩展字段6
    ATTRIBUTE7        VARCHAR2(150),--扩展字段7
    ATTRIBUTE8        VARCHAR2(150),--扩展字段8
    ATTRIBUTE9        VARCHAR2(150),--扩展字段9
    ATTRIBUTE10       VARCHAR2(150),--扩展字段10
    ATTRIBUTE11       VARCHAR2(150),--扩展字段11
    ATTRIBUTE12       VARCHAR2(150),--扩展字段12
    ATTRIBUTE13       VARCHAR2(150),--扩展字段13
    ATTRIBUTE14       VARCHAR2(150),--扩展字段14
    ATTRIBUTE15       VARCHAR2(150)--扩展字段15
)
    tablespace APPS_TS_TX_DATA
    pctfree 10
    initrans 1
    maxtrans 255
    storage
(
    initial
    128K
    next
    128K
    minextents
    1
    maxextents
    unlimited
    pctincrease
    0
);
-- Create/Recreate indexes 
create index FA.MFA_RETIREMENT_HEADERS_ALL_N1 on FA.MFA_RETIREMENT_HEADERS_ALL (DOCNO)
    tablespace FAX
    pctfree 10
    initrans 2
    maxtrans 255
    storage
    (
    initial 40K
    next 40K
    minextents 1
    maxextents 505
    pctincrease 0
    );
-- Grant/Revoke object privileges 
grant select, insert, update, delete, references, alter, index on FA.MFA_RETIREMENT_HEADERS_ALL to APPS with grant option;

```

[返回目录](#目录)

---

## 8. 表 MFA_TAKE_STOCK_PERIODS_ALL - 盘点期间设定表
<a id="mfa-take-stock-periods-all"></a>

```sql
/*==================================================================================*/
-- Create table
create table FA.MFA_TAKE_STOCK_PERIODS_ALL
(
    ID                  NUMBER       not null,--主键ID
    BOOK_TYPE_CODE      VARCHAR2(30) not null,--资产账簿类型
    PERIOD_NAME         VARCHAR2(10) not null,--期间名称
    DESCRIPTION         VARCHAR2(60),--说明/描述
    YEAR                NUMBER(4)    not null,--年度/使用年限
    HALF_YEAR           VARCHAR2(2)  not null,--半年度
    FIRST_END_DATE_EMP  VARCHAR2(60),--第一次员工盘点截止日期
    FIRST_END_DATE_BOSS VARCHAR2(60),--第一次主管确认截止日期
    SECOND_CHECK_DATE_B DATE,--第二次复盘开始日期
    SECOND_CHECK_DATE_E DATE,--第二次复盘结束日期
    MAIL_SUBJECT        VARCHAR2(60),--邮件主题
    CHECK_STATUS        VARCHAR2(2) default 'N',--盘点状态
    CLOSE_FLAG          VARCHAR2(1) default 'N',--关闭标识
    START_DATE          DATE,--开始日期
    END_DATE            DATE,--结束日期
    ACCOUNTANT          VARCHAR2(10),--会计人员
    MIS_OWNER           VARCHAR2(10),--MIS负责人
    SOB_ID              NUMBER       not null,--账套ID
    ORG_ID              NUMBER       not null,--组织ID
    CREATION_DATE       DATE         not null,--创建日期
    CREATED_BY          NUMBER       not null,--创建人ID
    LAST_UPDATE_DATE    DATE         not null,--最后更新日期
    LAST_UPDATED_BY     NUMBER       not null,--最后更新人ID
    LAST_UPDATE_LOGIN   NUMBER,--最后更新登录ID
    CURRENT_PERIOD      VARCHAR2(1)--当前期间标识
)
    tablespace FAD
    pctfree 10
    pctused 0
    initrans 1
    maxtrans 255
    storage
(
    initial
    128K
    next
    128K
    minextents
    1
    maxextents
    unlimited
    pctincrease
    0
);
-- Create/Recreate primary, unique and foreign key constraints 
alter table FA.MFA_TAKE_STOCK_PERIODS_ALL
    add primary key (ID)
        using index
            tablespace FAX
            pctfree 10
            initrans 2
            maxtrans 255
            storage
            (
            initial 1M
            next 1M
            minextents 1
            maxextents unlimited
            pctincrease 0
            );
-- Grant/Revoke object privileges 
grant select, insert, update, delete, references, alter, index on FA.MFA_TAKE_STOCK_PERIODS_ALL to APPS with grant option;

```

[返回目录](#目录)

---

## 9. 表 MFA_TAKE_STOCK_HEADERS_ALL - 资产盘点单据资料主表
<a id="mfa-take-stock-headers-all"></a>

```sql
/*==================================================================================*/
-- Create table
create table FA.MFA_TAKE_STOCK_HEADERS_ALL
(
    STOCK_HEADER_ID     NUMBER       not null,--盘点单据头ID
    BOOK_TYPE_CODE      VARCHAR2(15),--资产账簿类型
    STATUS              VARCHAR2(5),--状态
    SIGN_NO             VARCHAR2(20) not null,--签核单号
    CREATION_DATE       DATE         not null,--创建日期
    CREATED_BY          NUMBER       not null,--创建人ID
    LAST_UPDATE_DATE    DATE         not null,--最后更新日期
    LAST_UPDATED_BY     NUMBER       not null,--最后更新人ID
    LAST_UPDATE_LOGIN   NUMBER,--最后更新登录ID
    DOC_ROLE            VARCHAR2(320),--单据角色
    DOC_PROXY_ROLE      VARCHAR2(320),--单据代理角色
    DOC_AG_ROLE         VARCHAR2(320),--单据授权/代理组角色
    COMMENTS            VARCHAR2(4000),--备注/审批意见
    PRIORITY            VARCHAR2(20),--优先级
    CLASSIFIED          VARCHAR2(20),--密级/分类
    APPROVE_STATUS_CODE VARCHAR2(25),--审批状态代码
    DOCUMENT_CODE       VARCHAR2(35),--文件/单据类型代码
    WF_ITEM_TYPE        VARCHAR2(8),--工作流项目类型
    WF_ITEM_KEY         VARCHAR2(240),--工作流项目键值
    PERIOD_ID           NUMBER,--盘点期间ID
    USER_ID             NUMBER,--盘点用户ID
    ORGANIZATION_ID     NUMBER,--组织机构ID
    PERSON_ID           NUMBER,--人员ID
    ATTRIBUTE1          VARCHAR2(150),--扩展字段1
    ATTRIBUTE2          VARCHAR2(150),--扩展字段2
    ATTRIBUTE3          VARCHAR2(150),--扩展字段3
    ATTRIBUTE4          VARCHAR2(150),--扩展字段4
    ATTRIBUTE5          VARCHAR2(150),--扩展字段5
    ATTRIBUTE6          VARCHAR2(150),--扩展字段6
    ATTRIBUTE7          VARCHAR2(150),--扩展字段7
    ATTRIBUTE8          VARCHAR2(150),--扩展字段8
    ATTRIBUTE9          VARCHAR2(150),--扩展字段9
    ATTRIBUTE10         VARCHAR2(150),--扩展字段10
    ATTRIBUTE11         VARCHAR2(150),--扩展字段11
    ATTRIBUTE12         VARCHAR2(150),--扩展字段12
    ATTRIBUTE13         VARCHAR2(150),--扩展字段13
    ATTRIBUTE14         VARCHAR2(150),--扩展字段14
    ATTRIBUTE15         VARCHAR2(150),--扩展字段15
    ORG_ID              NUMBER,--组织ID
    SET_OF_BOOKS_ID     NUMBER--账套ID
)
    tablespace FAD
    pctfree 10
    pctused 40
    initrans 1
    maxtrans 255
    storage
(
    initial
    128K
    next
    128K
    minextents
    1
    maxextents
    unlimited
    pctincrease
    0
);
-- Add comments to the columns 
comment on column FA.MFA_TAKE_STOCK_HEADERS_ALL.USER_ID
    is 'take stock user_id, 絃翴user id';
comment on column FA.MFA_TAKE_STOCK_HEADERS_ALL.ORGANIZATION_ID
    is 'PS_DEPARTMENT_ALL.organization_id';
-- Create/Recreate indexes 
create index FA.MFA_TAKE_STOCK_HEADERS_N1 on FA.MFA_TAKE_STOCK_HEADERS_ALL (TO_CHAR(STOCK_HEADER_ID))
    tablespace FAX
    pctfree 10
    initrans 2
    maxtrans 255
    storage
    (
    initial 40K
    next 40K
    minextents 1
    maxextents 505
    pctincrease 0
    );
-- Grant/Revoke object privileges 
grant select, insert, update, delete, references, alter, index on FA.MFA_TAKE_STOCK_HEADERS_ALL to APPS with grant option;

```

[返回目录](#目录)

---

## 10. 表 MFA_RETRANSF_HEADERS_ALL - 已除财务帐资产异动申请单主表
<a id="mfa-retransf-headers-all"></a>

```sql
/*==================================================================================*/
-- Create table
create table FA.MFA_RETRANSF_HEADERS_ALL
(
    DOCNO               VARCHAR2(15) not null,--单据编号
    BOOK_TYPE_CODE      VARCHAR2(15),--资产账簿类型
    AP_EMPID            NUMBER(15),--申请人员工ID
    AP_EMPNO            VARCHAR2(12),--申请人员工号
    AP_DEPTNO           VARCHAR2(10),--申请部门编号
    AP_DATE             DATE,--申请日期
    EMPID_O             NUMBER(15),--原员工ID
    EMPNO_O             VARCHAR2(12),--原员工/原保管人工号
    DEPTNO_O            VARCHAR2(12),--原部门编号
    EMPID_N             NUMBER(15),--新员工ID
    EMPNO_N             VARCHAR2(12),--新员工/新保管人工号
    DEPTNO_N            VARCHAR2(12),--新部门编号
    DESCRIPTION         VARCHAR2(2000),--说明/描述
    STATUS              VARCHAR2(20),--状态
    APPROVAL_DATE       DATE,--审批完成日期
    CREATED_BY          NUMBER(15),--创建人ID
    CREATION_DATE       DATE,--创建日期
    LAST_UPDATE_LOGIN   NUMBER(15),--最后更新登录ID
    LAST_UPDATED_BY     NUMBER(15),--最后更新人ID
    LAST_UPDATE_DATE    DATE,--最后更新日期
    COMMENTS            VARCHAR2(4000),--备注/审批意见
    APPROVE_STATUS_CODE VARCHAR2(25),--审批状态代码
    DOCUMENT_CODE       VARCHAR2(35),--文件/单据类型代码
    WF_ITEM_TYPE        VARCHAR2(8),--工作流项目类型
    WF_ITEM_KEY         VARCHAR2(240),--工作流项目键值
    ORG_ID              NUMBER(15)--组织ID
)
    tablespace APPS_TS_TX_DATA
    pctfree 10
    initrans 1
    maxtrans 255
    storage
(
    initial
    128K
    next
    128K
    minextents
    1
    maxextents
    unlimited
    pctincrease
    0
);
-- Create/Recreate primary, unique and foreign key constraints 
alter table FA.MFA_RETRANSF_HEADERS_ALL
    add constraint MFA_RETRANSF_DOCNO_PK primary key (DOCNO)
        using index
            tablespace APPS_TS_TX_DATA
            pctfree 10
            initrans 2
            maxtrans 255
            storage
            (
            initial 128K
            next 128K
            minextents 1
            maxextents unlimited
            pctincrease 0
            );
-- Grant/Revoke object privileges 
grant select, insert, update, delete, references, alter, index on FA.MFA_RETRANSF_HEADERS_ALL to APPS with grant option;

```

[返回目录](#目录)

---

## 11. 表 MFA_RETRANSF_DETAILS_ALL - 已除财务帐资产异动申请单明细表
<a id="mfa-retransf-details-all"></a>

```sql
/*==================================================================================*/
-- Create table
create table FA.MFA_RETRANSF_DETAILS_ALL
(
    LINE                  NUMBER(15)   not null,--明细行号
    ASSET_ID              NUMBER(15),--资产ID
    DOCNO                 VARCHAR2(15) not null,--单据编号
    CODE_COMBINATION_ID_O NUMBER(15),--原会计科目组合ID
    CODE_COMBINATION_ID_N NUMBER(15),--新会计科目组合ID
    DEPTNO_O              VARCHAR2(20),--原部门编号
    DEPTNO_N              VARCHAR2(20),--新部门编号
    EMPID_O               NUMBER(15),--原员工ID
    EMPNO_O               VARCHAR2(10),--原员工/原保管人工号
    EMPID_N               NUMBER(15),--新员工ID
    EMPNO_N               VARCHAR2(10),--新员工/新保管人工号
    LOCATION_ID_O         NUMBER(15),--原地点ID
    LOCATION_O            VARCHAR2(50),--原地点/原保管地
    LOCATION_ID_N         NUMBER(15),--新地点ID
    LOCATION_N            VARCHAR2(50),--新地点/新保管地
    DESCRIPTION           VARCHAR2(100),--明细说明
    CREATED_BY            NUMBER(15),--创建人ID
    CREATION_DATE         DATE,--创建日期
    LAST_UPDATE_LOGIN     NUMBER(15),--最后更新登录ID
    LAST_UPDATED_BY       NUMBER(15),--最后更新人ID
    LAST_UPDATE_DATE      DATE--最后更新日期
)
    tablespace APPS_TS_TX_DATA
    pctfree 10
    initrans 1
    maxtrans 255
    storage
(
    initial
    128K
    next
    128K
    minextents
    1
    maxextents
    unlimited
    pctincrease
    0
);
-- Create/Recreate primary, unique and foreign key constraints 
alter table FA.MFA_RETRANSF_DETAILS_ALL
    add constraint MFA_RETRANSF_DETAIL_PK primary key (DOCNO, LINE)
        using index
            tablespace APPS_TS_TX_DATA
            pctfree 10
            initrans 2
            maxtrans 255
            storage
            (
            initial 128K
            next 128K
            minextents 1
            maxextents unlimited
            pctincrease 0
            );
-- Grant/Revoke object privileges 
grant select, insert, update, delete, references, alter, index on FA.MFA_RETRANSF_DETAILS_ALL to APPS with grant option;

```

[返回目录](#目录)

---

## 12. 表 MFA_TAKE_STOCK_ALL - 资产盘点资产资料表
<a id="mfa-take-stock-all"></a>

```sql
/*==================================================================================*/
-- Create table
create table FA.MFA_TAKE_STOCK_ALL
(
    STOCK_ID                NUMBER       not null,--盘点资产记录ID
    STOCK_HEADER_ID         NUMBER,--盘点单据头ID
    PERIOD_NAME             VARCHAR2(10) not null,--期间名称
    ASSET_ID                NUMBER(15)   not null,--资产ID
    ASSET_NUMBER            VARCHAR2(15) not null,--资产编号
    ADESCRIPTION            VARCHAR2(80),--资产描述
    UNITS                   NUMBER       not null,--数量
    DPIS                    DATE         not null,--资产启用日期/入账日期
    DEPT                    VARCHAR2(25),--部门编号
    DEPT_NAME               VARCHAR2(80),--部门名称
    CAT                     VARCHAR2(40),--资产类别
    YEAR                    NUMBER,--资产使用年限
    EMPNO                   VARCHAR2(30),--员工编号
    NAME                    VARCHAR2(40),--保管人/使用人姓名
    LOCATION                VARCHAR2(30),--账面地点
    COST                    NUMBER       not null,--成本金额
    GRAND_DEPRECIATION      NUMBER,--累计折旧
    SURPLUS_VALUE           NUMBER,--剩余价值
    DEPRECIATION            NUMBER,--本期折旧/折旧金额
    SIGN_EMPNO              VARCHAR2(10),--签核人员工号
    BOSS                    VARCHAR2(10),--主管工号
    STATUS                  VARCHAR2(40),--盘点状态
    SIGN                    VARCHAR2(1),--签核标识
    APPROVAL_FLAG           VARCHAR2(2),--核准标识
    SIGN_NO                 VARCHAR2(20),--签核单号
    SECOND_CHECK            VARCHAR2(1),--是否二次复盘
    CREATION_DATE           DATE,--创建日期
    CREATED_BY              NUMBER,--创建人ID
    LAST_UPDATED_DATE       DATE,--最后更新日期
    LAST_UPDATED_BY         NUMBER,--最后更新人ID
    NEED_CALIBRATE          VARCHAR2(20),--是否需要校验/校准
    VENDOR_ID               NUMBER,--供应商ID
    VENDOR_NAME             VARCHAR2(80),--供应商名称
    MAKER_SERIAL_NO         VARCHAR2(255),--制造商序列号
    ACTUAL_LOCATION         VARCHAR2(255),--实际地点
    CALIBRATION_TYPE        VARCHAR2(30),--校准类型
    CALIBRATION_VENDOR_NAME VARCHAR2(80),--校准供应商名称
    CONFIRM_DATE            DATE,--确认日期
    APPROVED_DATE           DATE,--核准日期
    BOSS_CONFIRM_FLAG       VARCHAR2(1),--主管确认标识
    KEEPER                  VARCHAR2(10),--保管人工号
    BOSS_EMPNO              VARCHAR2(10),--主管员工号
    PERIOD_ID               NUMBER,--盘点期间ID
    COMMENTS                VARCHAR2(255),--盘点备注
    ASSET_STATUS            VARCHAR2(20),--资产状态
    ASSISTANT_EMPNO         VARCHAR2(10),--助理员工号
    ACTUAL_ASSIGNEE         VARCHAR2(10),--实际保管人/使用人
    SECOND_COUNT_STATUS     VARCHAR2(20),--二次盘点状态
    SECOND_COUNT_COMMENTS   VARCHAR2(255),--二次盘点备注
    SECOND_ASSIGNEE         VARCHAR2(10),--二次盘点负责人
    SECOND_COUNT_DATE       DATE,--二次盘点日期
    REJECT_REASON           VARCHAR2(500)--驳回原因
)
    tablespace FAD
    pctfree 10
    pctused 0
    initrans 1
    maxtrans 255
    storage
(
    initial
    128K
    next
    128K
    minextents
    1
    maxextents
    unlimited
    pctincrease
    0
);
-- Add comments to the columns 
comment on column FA.MFA_TAKE_STOCK_ALL.STOCK_ID
    is 'mfa_take_stock_s.nextval';
comment on column FA.MFA_TAKE_STOCK_ALL.SECOND_COUNT_STATUS
    is '狡絃篈';
comment on column FA.MFA_TAKE_STOCK_ALL.SECOND_COUNT_COMMENTS
    is '狡絃称爹';
comment on column FA.MFA_TAKE_STOCK_ALL.SECOND_ASSIGNEE
    is '狡絃';
comment on column FA.MFA_TAKE_STOCK_ALL.SECOND_COUNT_DATE
    is '狡絃ら';
comment on column FA.MFA_TAKE_STOCK_ALL.REJECT_REASON
    is 'REJECT';
-- Create/Recreate primary, unique and foreign key constraints 
alter table FA.MFA_TAKE_STOCK_ALL
    add constraint MFA_TAKE_STOCK_PK1 primary key (STOCK_ID)
        using index
            tablespace APPS_TS_TX_DATA
            pctfree 10
            initrans 2
            maxtrans 255
            storage
            (
            initial 128K
            next 128K
            minextents 1
            maxextents unlimited
            pctincrease 0
            );
-- Create/Recreate indexes 
create index FA.MFA_TAKE_STOCK_N1 on FA.MFA_TAKE_STOCK_ALL (ASSET_ID, PERIOD_ID)
    tablespace FAX
    pctfree 10
    initrans 2
    maxtrans 255
    storage
    (
    initial 40K
    next 5680K
    minextents 1
    maxextents 505
    pctincrease 50
    );
-- Grant/Revoke object privileges 
grant select, insert, update, delete, references, alter, index on FA.MFA_TAKE_STOCK_ALL to APPS with grant option;

```

[返回目录](#目录)

---

## 13. 视图 MFA_RETIRED_EBIDDING_V - 已除财务帐需 eBidding 资产明细表
<a id="mfa-retired-ebidding-v"></a>

```sql
/*==================================================================================*/
CREATE OR REPLACE VIEW MFA_RETIRED_EBIDDING_V AS
SELECT DISTINCT RD.BOOK_TYPE_CODE,
                RD.ASSET_ID,
                FA.ASSET_NUMBER,
                FA.ASSET_TYPE,
                FA.DESCRIPTION                              ASSET_DESC,
                FA.CURRENT_UNITS                            ASSET_UNIT,
                FA.ATTRIBUTE_CATEGORY_CODE                  ASSET_CATEGORY,
                RD.APPLY_REASON1                            RETIRED_REASON,
                RD.APPLY_REASON2                            RETIRED_REASON_DETAIL,
                RD.APPLY_REASON1 || ' ' || RD.APPLY_REASON2 RETIRED_RMK,
                RD.SALES                                    APPRAISE_SALE_AMOUNT,
                RD.SALES_CURRENCY,
                RD.ASSET_COST                               ORIGINAL_COST,
                RD.UNDEPRN_AMOUNT
FROM MFA_RETIREMENT_DETAILS_ALL RD,
     FA_ADDITIONS FA
WHERE RD.ASSET_ID = FA.ASSET_ID
  AND RD.STATUS = 'A'
  AND NVL(RD.EBID_FLAG, 'N') = 'Y';
```

[返回目录](#目录)

---

## 14. 视图 MFA_RETIRED_LIST_V - 已除财务帐待处置资产明细表
<a id="mfa-retired-list-v"></a>

```sql
/*==================================================================================*/
CREATE OR REPLACE VIEW MFA_RETIRED_LIST_V AS
SELECT DISTINCT FAV.ASSET_ID,
                FAV.ASSET_NUMBER,
                FAV.DESCRIPTION                      ASSET_DESC,
                FAV.ASSET_TYPE,
                FAV.ASSET_CATEGORY_ID,
                FAV.ASSET_KEY_CCID,
                FAV.IN_USE_FLAG,
                FAC.CAPITALIZE_FLAG,
                FAC.SEGMENT1 || '.' || FAC.SEGMENT2  CATEGORY_SEG,
                FAC.DESCRIPTION                      CATEGORY_DESC,
                FAL.SEGMENT1 || '.' || FAL.SEGMENT2  LOCATION_DESC,
                FFV.FLEX_VALUE                       ASSET_KEY,
                FFV.DESCRIPTION                      ASSET_KEY_DESC,
                FDH.BOOK_TYPE_CODE,
                FDH.CODE_COMBINATION_ID,
                FDH.LOCATION_ID,
                FDH.ASSIGNED_TO,
                PEF.FIRST_NAME                       EMP_NO,
                PEF.LAST_NAME                        EMP_NAME,
                PEF.FULL_NAME,
                GCC.SEGMENT2                         DEPTNO,
                (SELECT PDA.NAME
                 FROM MHR_DEPARTMENTS_ALL PDA
                 WHERE GCC.SEGMENT2 = PDA.DEPTNO
                   AND PDA.ORG_ID = FSP.ORG_ID)      DEPT_NAME,
                FAR.DATE_RETIRED,
                ROUND(SYSDATE - FAR.DATE_RETIRED, 2) RETIRED_DAY,
                FRD.RETIRED_ID,
                NVL(FRD.RETIRED_TYPE,
                    (SELECT DISTINCT APPLY_REASON1
                     FROM MFA_RETIREMENT_DETAILS_ALL
                     WHERE BOOK_TYPE_CODE = FDH.BOOK_TYPE_CODE
                       AND STATUS = 'A'
                       AND ASSET_ID = FAV.ASSET_ID
                       AND ROWNUM = 1))              RETIRED_TYPE,
                NVL(FRD.RETIRED_STATUS, 'New')       RETIRED_STATUS,
                FRD.SEND_BY,
                (SELECT DESCRIPTION
                 FROM FND_USER
                 WHERE USER_ID = FRD.SEND_BY)        SEND_NAME,
                FRD.SEND_DATE,
                FRD.APPROVE_BY,
                (SELECT DESCRIPTION
                 FROM FND_USER
                 WHERE USER_ID = FRD.APPROVE_BY)     APPROVE_NAME,
                FRD.REJECT_REASON,
                FSP.ORG_ID
FROM MFA_ADDITIONS_VL FAV,
     FA_CATEGORIES FAC,
     FA_LOCATIONS FAL,
     FA_ASSET_KEYWORDS FAK,
     FND_FLEX_VALUES_VL FFV,
     FA_DISTRIBUTION_HISTORY FDH,
     FA_RETIREMENTS FAR,
     PER_ALL_PEOPLE_F PEF,
     GL_CODE_COMBINATIONS GCC,
     FINANCIALS_SYSTEM_PARAMS_ALL FSP,
     GL_LEDGERS GL,
     MFA_RETIRED_STATE_DETAIL_ALL FRD
WHERE FAV.ASSET_ID = FDH.ASSET_ID
  AND FAV.ASSET_CATEGORY_ID = FAC.CATEGORY_ID
  AND FAC.CAPITALIZE_FLAG = 'YES'
  AND FAL.LOCATION_ID = FDH.LOCATION_ID
  AND FAV.ASSET_KEY_CCID = FAK.CODE_COMBINATION_ID
  AND FFV.FLEX_VALUE_SET_ID = 1008919
  AND FAK.SEGMENT1 = FFV.FLEX_VALUE
  AND FDH.TRANSACTION_HEADER_ID_OUT IS NULL
  AND FDH.RETIREMENT_ID = FAR.RETIREMENT_ID
  AND FDH.ASSET_ID = FAR.ASSET_ID
  AND FAR.STATUS = 'PROCESSED'
  AND FDH.ASSIGNED_TO = PEF.PERSON_ID(+)
  AND SYSDATE BETWEEN PEF.EFFECTIVE_START_DATE AND PEF.EFFECTIVE_END_DATE
  --AND FDH.BOOK_TYPE_CODE = :P_BOOK
  AND GCC.CODE_COMBINATION_ID = FDH.CODE_COMBINATION_ID
  AND FSP.SET_OF_BOOKS_ID = GL.LEDGER_ID
  AND GL.SHORT_NAME = SUBSTR(FDH.BOOK_TYPE_CODE, 1, 3)
  AND FDH.RETIREMENT_ID IS NOT NULL
  AND FAV.ASSET_ID = FRD.ASSET_ID(+)
  AND FAV.ASSET_ID NOT IN
      (SELECT ASSET_ID
       FROM MFA_RETIREMENT_DETAILS_ALL
       WHERE BOOK_TYPE_CODE = FDH.BOOK_TYPE_CODE
         AND STATUS = 'A'
         AND APPLY_REASON1 IN ('锣芥', '絃莲'))
--AND (:P_RETIRED_STATUS=FRD.RETIRED_STATUS OR :P_RETIRED_STATUS IS NULL)
--AND TRUNC(FAR.DATE_RETIRED)>=:P_DATE
--AND FAV.ASSET_NUMBER = 'KE01A0001846'
UNION
--Expensed Asset
SELECT DISTINCT FAV.ASSET_ID,
                FAV.ASSET_NUMBER,
                FAV.DESCRIPTION                          ASSET_DESC,
                FAV.ASSET_TYPE,
                FAV.ASSET_CATEGORY_ID,
                FAV.ASSET_KEY_CCID,
                FAV.IN_USE_FLAG,
                FAC.CAPITALIZE_FLAG,
                FAC.SEGMENT1 || '.' || FAC.SEGMENT2      CATEGORY_SEG,
                FAC.DESCRIPTION                          CATEGORY_DESC,
                FAL.SEGMENT1 || '.' || FAL.SEGMENT2      LOCATION_DESC,
                FFV.FLEX_VALUE                           ASSET_KEY,
                FFV.DESCRIPTION                          ASSET_KEY_DESC,
                FDH.BOOK_TYPE_CODE,
                FDH.CODE_COMBINATION_ID,
                FDH.LOCATION_ID,
                FDH.ASSIGNED_TO,
                PEF.FIRST_NAME                           EMP_NO,
                PEF.LAST_NAME                            EMP_NAME,
                PEF.FULL_NAME,
                GCC.SEGMENT2                             DEPTNO,
                (SELECT PDA.NAME
                 FROM MHR_DEPARTMENTS_ALL PDA
                 WHERE GCC.SEGMENT2 = PDA.DEPTNO
                   AND PDA.ORG_ID = FSP.ORG_ID)          DEPT_NAME,
                FAV.LAST_UPDATE_DATE                     DATE_RETIRED,
                ROUND(SYSDATE - FAV.LAST_UPDATE_DATE, 2) RETIRED_DAY,
                FRD.RETIRED_ID,
                NVL(FRD.RETIRED_TYPE,
                    (SELECT DISTINCT APPLY_REASON1
                     FROM MFA_RETIREMENT_DETAILS_ALL
                     WHERE BOOK_TYPE_CODE = FDH.BOOK_TYPE_CODE
                       AND STATUS = 'A'
                       AND ASSET_ID = FAV.ASSET_ID
                       AND ROWNUM = 1))                  RETIRED_TYPE,
                NVL(FRD.RETIRED_STATUS, 'New')           RETIRED_STATUS,
                FRD.SEND_BY,
                (SELECT DESCRIPTION
                 FROM FND_USER
                 WHERE USER_ID = FRD.SEND_BY)            SEND_NAME,
                FRD.SEND_DATE,
                FRD.APPROVE_BY,
                (SELECT DESCRIPTION
                 FROM FND_USER
                 WHERE USER_ID = FRD.APPROVE_BY)         APPROVE_NAME,
                FRD.REJECT_REASON,
                FSP.ORG_ID
FROM MFA_ADDITIONS_VL FAV,
     FA_CATEGORIES FAC,
     FA_LOCATIONS FAL,
     FA_ASSET_KEYWORDS FAK,
     FND_FLEX_VALUES_VL FFV,
     FA_DISTRIBUTION_HISTORY FDH,
     PER_ALL_PEOPLE_F PEF,
     GL_CODE_COMBINATIONS GCC,
     FINANCIALS_SYSTEM_PARAMS_ALL FSP,
     GL_LEDGERS GL,
     MFA_RETIRED_STATE_DETAIL_ALL FRD
WHERE FAV.ASSET_ID = FDH.ASSET_ID
  AND FAV.ASSET_CATEGORY_ID = FAC.CATEGORY_ID
  AND FAV.IN_USE_FLAG = 'NO'
  AND FAC.CAPITALIZE_FLAG = 'NO'
  AND FAL.LOCATION_ID = FDH.LOCATION_ID
  AND FAV.ASSET_KEY_CCID = FAK.CODE_COMBINATION_ID
  AND FFV.FLEX_VALUE_SET_ID = 1008919
  AND FAK.SEGMENT1 = FFV.FLEX_VALUE
  AND FDH.TRANSACTION_HEADER_ID_OUT IS NULL
  AND FDH.ASSIGNED_TO = PEF.PERSON_ID(+)
  AND SYSDATE BETWEEN PEF.EFFECTIVE_START_DATE AND PEF.EFFECTIVE_END_DATE
  --AND FDH.BOOK_TYPE_CODE = :P_BOOK
  AND GCC.CODE_COMBINATION_ID = FDH.CODE_COMBINATION_ID
  AND FSP.SET_OF_BOOKS_ID = GL.LEDGER_ID
  AND GL.SHORT_NAME = SUBSTR(FDH.BOOK_TYPE_CODE, 1, 3)
  AND FAV.ASSET_ID = FRD.ASSET_ID(+)
  AND FAV.ASSET_ID NOT IN
      (SELECT ASSET_ID
       FROM MFA_RETIREMENT_DETAILS_ALL
       WHERE BOOK_TYPE_CODE = FDH.BOOK_TYPE_CODE
         AND STATUS = 'A'
         AND APPLY_REASON1 IN ('锣芥', '絃莲'))

```

[返回目录](#目录)

---

## 15. 视图 MFA_RETIREMENT_SIGN_V - 资产处分申请单签核明细表
<a id="mfa-retirement-sign-v"></a>

```sql
/*==================================================================================*/
CREATE OR REPLACE VIEW MFA_RETIREMENT_SIGN_V AS
SELECT fb.BOOK_TYPE_CODE,
       MDA.RETIREMENT_APPLY_ID,
       mda.DOCNO,
       fa.asset_number,
       fa.description,
       fa.asset_number || '   ' || fa.description                            ASSET_DESC,
       fa.asset_type,
       fb.ORIGINAL_COST,
       fb.SALVAGE_VALUE,
       fb.ADJUSTED_COST,
       fds.DEPRN_RESERVE,
       fds.DEPRN_RUN_DATE,
       mda.undeprn_amount,
       fb.DEPRECIATE_FLAG,
       fb.DEPRN_START_DATE,
       fb.LIFE_IN_MONTHS,
       fb.DATE_PLACED_IN_SERVICE,
       mda.APPLY_REASON1,
       mda.APPLY_REASON2,
       mda.APPLY_EMPNO,
       mda.SALES,
       mda.SALES_CURRENCY,
       fb.PRORATE_DATE,
       mda.ASSET_COST,
       DECODE(mda.EBID_FLAG, 'Y', 'Yes', 'No')                               EBID_FLAG,
       mda.APPROVAL_DATE,
       MONTHS_BETWEEN(TO_DATE(TO_CHAR(fds.DEPRN_RUN_DATE, 'YYYYMM'), 'YYYYMM'),
                      TO_DATE(TO_CHAR(fb.PRORATE_DATE, 'YYYYMM'), 'YYYYMM')) UNDEPRN_MONTH,
       fa.ATTRIBUTE1,
       fa.ATTRIBUTE2,
       fa.ATTRIBUTE3,
       fa.ATTRIBUTE4,
       fa.ATTRIBUTE5,
       fa.ATTRIBUTE6,
       fa.ATTRIBUTE7,
       fa.ATTRIBUTE8,
       fa.ATTRIBUTE9,
       fa.ATTRIBUTE10,
       fa.ATTRIBUTE11,
       fa.ATTRIBUTE12,
       fa.ATTRIBUTE13,
       fa.ATTRIBUTE14,
       fa.ATTRIBUTE15,
       fa.ATTRIBUTE16,
       fa.ATTRIBUTE17,
       fa.ATTRIBUTE18,
       fa.ATTRIBUTE19,
       fa.ATTRIBUTE20,
       fa.ATTRIBUTE21,
       fa.ATTRIBUTE22,
       fa.ATTRIBUTE23,
       fa.ATTRIBUTE24,
       fa.ATTRIBUTE25,
       fa.ATTRIBUTE26,
       fa.ATTRIBUTE27,
       fa.ATTRIBUTE28,
       fa.ATTRIBUTE29,
       fa.ATTRIBUTE30
FROM Fa_Books_v fb,
     mfa_retirement_details_all mda,
     fa_additions fa, --,mhr_employee_v me
     FA_DEPRN_SUMMARY fds
WHERE NVL(DATE_INEFFECTIVE, SYSDATE) >= SYSDATE
  AND fb.asset_id = mda.asset_id
  AND fb.asset_id = fa.asset_id
  AND fds.asset_id = fa.asset_id
  AND fds.PERIOD_COUNTER IN
      (SELECT MAX(PERIOD_COUNTER)
       FROM FA_DEPRN_SUMMARY
       WHERE BOOK_TYPE_CODE = fds.BOOK_TYPE_CODE
         AND ASSET_ID = fds.ASSET_ID)

```

[返回目录](#目录)

---

## 16. 视图 MFA_ASSET_CHECK_V - 资产盘点资产资料源
<a id="mfa-asset-check-v"></a>

```sql
/*==================================================================================*/
CREATE OR REPLACE VIEW MFA_ASSET_CHECK_V AS
SELECT ad.asset_id,
       ad.asset_number                   asset_number,
       ad.description                    adescription,
       DH.UNITS_ASSIGNED                 UNITS,
       bk.date_placed_in_service         dpis,
       cc.segment2                       dept,
       ff.description                    dept_name,
       cat.description                   cat,
       bk.life_in_months / 12            year,
       pf.empno                          empno, --pf.first_name  empno --pf.employee_number
       pf.name                           name,  --pf.last_name name
       fl.segment1 || '.' || fl.segment2 location,
       bk.cost                           cost,
       bk.book_type_code                 fa_book_code,
       fbc.set_of_books_id               sob_id,
       fbc.last_period_counter,
       AD.ATTRIBUTE24                    ASSET_STATUS,
       AD.MANUFACTURER_NAME,
       AD.SERIAL_NUMBER,
       NVL(AD.ATTRIBUTE26, 'N')          NEED_CALIBRATE
FROM fnd_flex_values_vl ff, --fnd_flex_values ff
     fnd_flex_values ffv,
     fa_asset_keywords fak,
     fa_locations fl,
     fa_categories cat,
     gl_Code_Combinations cc,
     ps_employee pf,        --per_people_f pf
     fa_distribution_history dh,
     fa_additions ad,
     fa_books bk,
     fa_book_controls fbc
WHERE bk.book_type_code = fbc.book_type_code
  --and bk.book_type_code='MIC_COR_BOOKS'
  AND bk.transaction_header_id_out IS NULL
  AND bk.period_counter_fully_retired IS NULL
  AND ad.asset_id = bk.asset_id
  AND ad.in_use_flag = 'YES'
  AND dh.asset_id = bk.asset_id
  AND dh.book_type_code = bk.book_type_code
  AND dh.transaction_header_id_out IS NULL
  AND pf.person_id(+) = dh.assigned_to
  AND cc.code_combination_id = dh.code_combination_id
  AND cat.category_id = ad.asset_category_id
  AND fl.location_id = dh.location_id
  AND ff.flex_value = cc.segment2
  AND ff.flex_value_set_id =
      (SELECT fifg.flex_value_set_id
       FROM fnd_id_flex_segments fifg,
            fnd_id_flex_structures fift
       WHERE fifg.id_flex_code = fift.id_flex_code
         AND fifg.application_column_name = 'SEGMENT2'
         AND fift.id_flex_num =
             (SELECT chart_of_accounts_id
              FROM gl_sets_of_books
              WHERE set_of_books_id = fbc.set_of_books_id)
         AND fift.id_flex_code = 'GL#' --p_id_flex_code
         AND fift.id_flex_num = fifg.id_flex_num)
  AND fak.code_combination_id = ad.asset_key_ccid
  AND ffv.flex_value(+) = fak.segment1
  AND ffv.flex_value_set_id =
      (SELECT fifg.flex_value_set_id
       FROM fnd_id_flex_segments fifg,
            fnd_id_flex_structures fift
       WHERE fifg.id_flex_code = fift.id_flex_code
         AND fifg.application_column_name = 'SEGMENT1'
         AND fift.id_flex_num = 101     --p_id_flex_num      chart_of_accounts_id
         AND fift.id_flex_code = 'KEY#' --p_id_flex_code
         AND fift.id_flex_num = fifg.id_flex_num)
UNION
SELECT DISTINCT FAV.ASSET_ID,
                FAV.ASSET_NUMBER,
                FAV.DESCRIPTION                     ADESCRIPTION,
                FDH.UNITS_ASSIGNED                  UNITS,
                FAB.DATE_PLACED_IN_SERVICE          DPIS,
                GCC.SEGMENT2                        DEPT,
                FFV1.DESCRIPTION                    DEPT_NAME,
                FAC.DESCRIPTION                     CAT,
                FAB.LIFE_IN_MONTHS / 12             YEAR,
                PEF.FIRST_NAME                      EMPNO,
                PEF.LAST_NAME                       NAME,
                FAL.SEGMENT1 || '.' || FAL.SEGMENT2 LOCATION,
                0                                   COST,
                FDH.BOOK_TYPE_CODE                  FA_BOOK_CODE,
                FBC.SET_OF_BOOKS_ID                 SOB_ID,
                FBC.LAST_PERIOD_COUNTER,
                FAV.ATTRIBUTE24                     ASSET_STATUS,
                FAV.MANUFACTURER_NAME,
                FAV.SERIAL_NUMBER,
                --                FAV.ATTRIBUTE26 NEED_CALIBRATE
                NVL(FAV.ATTRIBUTE26, 'N')           NEED_CALIBRATE
FROM FA_ADDITIONS FAV,
     FA_CATEGORIES FAC,
     FA_LOCATIONS FAL,
     FA_ASSET_KEYWORDS FAK,
     FA_BOOKS FAB,
     FA_BOOK_CONTROLS FBC,
     FND_FLEX_VALUES_VL FFV,
     FND_FLEX_VALUES_VL FFV1,
     FA_DISTRIBUTION_HISTORY FDH,
     FA_RETIREMENTS FAR,
     PER_ALL_PEOPLE_F PEF,
     GL_CODE_COMBINATIONS GCC,
     --FINANCIALS_SYSTEM_PARAMS_ALL FSP,
     --GL_LEDGERS GL,
     MFA_RETIRED_STATE_DETAIL_ALL FRD
WHERE FAV.ASSET_ID = FDH.ASSET_ID
  AND FAV.ASSET_CATEGORY_ID = FAC.CATEGORY_ID
  AND FAC.CAPITALIZE_FLAG = 'YES'
  AND FAL.LOCATION_ID = FDH.LOCATION_ID
  AND FAV.ASSET_ID = FAB.ASSET_ID
  AND FAB.BOOK_TYPE_CODE = FDH.BOOK_TYPE_CODE
  AND FAB.TRANSACTION_HEADER_ID_OUT IS NULL
  AND FAB.BOOK_TYPE_CODE = FBC.BOOK_TYPE_CODE
  AND FAV.ASSET_KEY_CCID = FAK.CODE_COMBINATION_ID
  AND FAK.SEGMENT1 = FFV.FLEX_VALUE
  AND FFV.FLEX_VALUE_SET_ID =
      (SELECT FIFG.FLEX_VALUE_SET_ID
       FROM FND_ID_FLEX_SEGMENTS FIFG,
            FND_ID_FLEX_STRUCTURES FIFT
       WHERE FIFG.ID_FLEX_CODE = FIFT.ID_FLEX_CODE
         AND FIFG.APPLICATION_COLUMN_NAME = 'SEGMENT1'
         AND FIFT.ID_FLEX_NUM = 101
         AND FIFT.ID_FLEX_CODE = 'KEY#' --p_id_flex_code
         AND FIFT.ID_FLEX_NUM = FIFG.ID_FLEX_NUM)
  AND FFV1.FLEX_VALUE = GCC.SEGMENT2
  AND FFV1.FLEX_VALUE_SET_ID =
      (SELECT FIFG.FLEX_VALUE_SET_ID
       FROM FND_ID_FLEX_SEGMENTS FIFG,
            FND_ID_FLEX_STRUCTURES FIFT
       WHERE FIFG.ID_FLEX_CODE = FIFT.ID_FLEX_CODE
         AND FIFG.APPLICATION_COLUMN_NAME = 'SEGMENT2'
         AND FIFT.ID_FLEX_NUM =
             (SELECT CHART_OF_ACCOUNTS_ID
              FROM GL_SETS_OF_BOOKS
              WHERE SET_OF_BOOKS_ID = FBC.SET_OF_BOOKS_ID)
         AND FIFT.ID_FLEX_CODE = 'GL#' --p_id_flex_code
         AND FIFT.ID_FLEX_NUM = FIFG.ID_FLEX_NUM)
  AND FDH.TRANSACTION_HEADER_ID_OUT IS NULL
  AND FDH.RETIREMENT_ID = FAR.RETIREMENT_ID
  AND FDH.ASSET_ID = FAR.ASSET_ID
  AND FAR.STATUS = 'PROCESSED'
  AND FDH.ASSIGNED_TO = PEF.PERSON_ID(+)
  AND SYSDATE BETWEEN PEF.EFFECTIVE_START_DATE AND PEF.EFFECTIVE_END_DATE
  AND FDH.BOOK_TYPE_CODE IN
      ('MKL_COR_BOOKS', 'MTK_COR_BOOKS', 'MIT_COR_BOOKS', 'MRC_COR_BOOKS')
  AND GCC.CODE_COMBINATION_ID = FDH.CODE_COMBINATION_ID
  --AND FSP.SET_OF_BOOKS_ID = GL.LEDGER_ID
  --AND GL.SHORT_NAME = SUBSTR (FDH.BOOK_TYPE_CODE, 1, 3)
  AND FDH.RETIREMENT_ID IS NOT NULL
  AND FAV.ASSET_ID = FRD.ASSET_ID(+)
  AND NVL(FRD.RETIRED_STATUS, 'New') <> 'Approved'
  AND FAV.ASSET_ID NOT IN
      (SELECT ASSET_ID
       FROM MFA_RETIREMENT_DETAILS_ALL
       WHERE BOOK_TYPE_CODE = FDH.BOOK_TYPE_CODE
         AND STATUS = 'A'
         AND APPLY_REASON1 IN ('锣芥', '絃莲'))
--AND (:P_RETIRED_STATUS=FRD.RETIRED_STATUS OR :P_RETIRED_STATUS IS NULL)
--AND TRUNC(FAR.DATE_RETIRED)>=:P_DATE
--AND FAV.ASSET_NUMBER = 'KE01A0001846'
UNION
--Expensed Asset
SELECT DISTINCT FAV.ASSET_ID,
                FAV.ASSET_NUMBER,
                FAV.DESCRIPTION                     ADESCRIPTION,
                FDH.UNITS_ASSIGNED                  UNITS,
                FAB.DATE_PLACED_IN_SERVICE          DPIS,
                GCC.SEGMENT2                        DEPT,
                FFV1.DESCRIPTION                    DEPT_NAME,
                FAC.DESCRIPTION                     CAT,
                FAB.LIFE_IN_MONTHS / 12             YEAR,
                PEF.FIRST_NAME                      EMPNO,
                PEF.LAST_NAME                       NAME,
                FAL.SEGMENT1 || '.' || FAL.SEGMENT2 LOCATION,
                0                                   COST,
                FDH.BOOK_TYPE_CODE                  FA_BOOK_CODE,
                FBC.SET_OF_BOOKS_ID                 SOB_ID,
                FBC.LAST_PERIOD_COUNTER,
                FAV.ATTRIBUTE24                     ASSET_STATUS,
                FAV.MANUFACTURER_NAME,
                FAV.SERIAL_NUMBER,
                --                FAV.ATTRIBUTE26 NEED_CALIBRATE
                NVL(FAV.ATTRIBUTE26, 'N')           NEED_CALIBRATE
FROM FA_ADDITIONS FAV,
     FA_CATEGORIES FAC,
     FA_LOCATIONS FAL,
     FA_ASSET_KEYWORDS FAK,
     FA_BOOKS FAB,
     FA_BOOK_CONTROLS FBC,
     FND_FLEX_VALUES_VL FFV,
     FND_FLEX_VALUES_VL FFV1,
     FA_DISTRIBUTION_HISTORY FDH,
     PER_ALL_PEOPLE_F PEF,
     GL_CODE_COMBINATIONS GCC,
     --FINANCIALS_SYSTEM_PARAMS_ALL FSP,
     --GL_LEDGERS GL,
     MFA_RETIRED_STATE_DETAIL_ALL FRD
WHERE FAV.ASSET_ID = FDH.ASSET_ID
  AND FAV.ASSET_CATEGORY_ID = FAC.CATEGORY_ID
  AND FAV.IN_USE_FLAG = 'NO'
  AND FAC.CAPITALIZE_FLAG = 'NO'
  AND FAL.LOCATION_ID = FDH.LOCATION_ID
  AND FAV.ASSET_ID = FAB.ASSET_ID
  AND FAB.BOOK_TYPE_CODE = FDH.BOOK_TYPE_CODE
  AND FAB.TRANSACTION_HEADER_ID_OUT IS NULL
  AND FAB.BOOK_TYPE_CODE = FBC.BOOK_TYPE_CODE
  AND FAV.ASSET_KEY_CCID = FAK.CODE_COMBINATION_ID
  AND FAK.SEGMENT1 = FFV.FLEX_VALUE
  AND FFV.FLEX_VALUE_SET_ID =
      (SELECT FIFG.FLEX_VALUE_SET_ID
       FROM FND_ID_FLEX_SEGMENTS FIFG,
            FND_ID_FLEX_STRUCTURES FIFT
       WHERE FIFG.ID_FLEX_CODE = FIFT.ID_FLEX_CODE
         AND FIFG.APPLICATION_COLUMN_NAME = 'SEGMENT1'
         AND FIFT.ID_FLEX_NUM = 101
         AND FIFT.ID_FLEX_CODE = 'KEY#' --p_id_flex_code
         AND FIFT.ID_FLEX_NUM = FIFG.ID_FLEX_NUM)
  AND FFV1.FLEX_VALUE = GCC.SEGMENT2
  AND FFV1.FLEX_VALUE_SET_ID =
      (SELECT FIFG.FLEX_VALUE_SET_ID
       FROM FND_ID_FLEX_SEGMENTS FIFG,
            FND_ID_FLEX_STRUCTURES FIFT
       WHERE FIFG.ID_FLEX_CODE = FIFT.ID_FLEX_CODE
         AND FIFG.APPLICATION_COLUMN_NAME = 'SEGMENT2'
         AND FIFT.ID_FLEX_NUM =
             (SELECT CHART_OF_ACCOUNTS_ID
              FROM GL_SETS_OF_BOOKS
              WHERE SET_OF_BOOKS_ID = FBC.SET_OF_BOOKS_ID)
         AND FIFT.ID_FLEX_CODE = 'GL#' --p_id_flex_code
         AND FIFT.ID_FLEX_NUM = FIFG.ID_FLEX_NUM)
  AND FDH.TRANSACTION_HEADER_ID_OUT IS NULL
  AND FDH.ASSIGNED_TO = PEF.PERSON_ID(+)
  AND SYSDATE BETWEEN PEF.EFFECTIVE_START_DATE AND PEF.EFFECTIVE_END_DATE
  AND FDH.BOOK_TYPE_CODE IN
      ('MKL_COR_BOOKS', 'MTK_COR_BOOKS', 'MIT_COR_BOOKS', 'MRC_COR_BOOKS')
  AND GCC.CODE_COMBINATION_ID = FDH.CODE_COMBINATION_ID
  --AND FSP.SET_OF_BOOKS_ID = GL.LEDGER_ID
  --AND GL.SHORT_NAME = SUBSTR (FDH.BOOK_TYPE_CODE, 1, 3)
  AND FAV.ASSET_ID = FRD.ASSET_ID(+)
  AND NVL(FRD.RETIRED_STATUS, 'New') <> 'Approved'
  AND FAV.ASSET_ID NOT IN
      (SELECT ASSET_ID
       FROM MFA_RETIREMENT_DETAILS_ALL
       WHERE BOOK_TYPE_CODE = FDH.BOOK_TYPE_CODE
         AND STATUS = 'A'
         AND APPLY_REASON1 IN ('锣芥', '絃莲'))
```

[返回目录](#目录)

---
