# Oracle APEX 开发完整指南

> 适用对象：Oracle APEX 初学者、企业内部低代码开发人员、需要维护 APEX 报表/表单/流程的开发者。  
> 目标：帮助你从页面结构、报表类型、列属性、页面项、LOV、动态动作、流程、安全和调试等方面，系统掌握 APEX 开发。

---

## 目录

1. [Oracle APEX 是什么](#1-oracle-apex-是什么)
2. [APEX 应用整体结构](#2-apex-应用整体结构)
3. [页面 Page 的组成](#3-页面-page-的组成)
4. [Region 区域详解](#4-region-区域详解)
5. [报表类型完整说明](#5-报表类型完整说明)
6. [报表列 Columns 属性详解](#6-报表列-columns-属性详解)
7. [页面项 Page Items 属性详解](#7-页面项-page-items-属性详解)
8. [LOV 下拉框 / Popup LOV](#8-lov-下拉框--popup-lov)
9. [按钮 Button 设计](#9-按钮-button-设计)
10. [Dynamic Action 动态动作](#10-dynamic-action-动态动作)
11. [Process 流程 / PL/SQL 处理](#11-process-流程--plsql-处理)
12. [Validation 验证](#12-validation-验证)
13. [页面跳转与传参](#13-页面跳转与传参)
14. [主从表页面开发](#14-主从表页面开发)
15. [权限、安全与防注入](#15-权限安全与防注入)
16. [调试与常见错误](#16-调试与常见错误)
17. [开发规范与命名建议](#17-开发规范与命名建议)
18. [常用代码模板](#18-常用代码模板)

---

## 1. Oracle APEX 是什么

Oracle APEX，全称 **Oracle Application Express**，是 Oracle 数据库内置的低代码 Web 开发平台。

它的特点：

- 基于 Oracle Database
- 使用 SQL / PL/SQL 作为主要后端逻辑
- 页面通过浏览器运行
- 内置报表、表单、图表、权限、Session、主题模板
- 适合快速开发企业内部系统

常见用途：

- 数据维护系统
- 查询报表系统
- 审批流程系统
- 业务后台管理系统
- Excel 替代型数据录入平台

---

## 2. APEX 应用整体结构

APEX 应用可以理解为：

```text
Application
├── Shared Components
│   ├── LOV
│   ├── Authorization Schemes
│   ├── Authentication
│   ├── Navigation Menu
│   └── Application Items
├── Pages
│   ├── Page 1
│   ├── Page 2
│   └── Page N
└── Supporting Objects
```

图示：

![APEX 应用结构](images/apex-application-architecture.svg)

### 2.1 Application 应用

一个 Application 就是一个完整系统，例如：

- 员工管理系统
- 订单查询系统
- 设备维修系统

### 2.2 Page 页面

Page 是用户实际访问的页面。每个页面都有 Page ID，例如：

```text
Page 1  Home
Page 7  Query Detail
Page 15 EMP_EDIT
Page 27 ADD_EMP
```

### 2.3 Shared Components 共享组件

共享组件用于放通用配置：

| 组件 | 说明 |
|---|---|
| List of Values | 下拉框、Popup LOV 数据源 |
| Navigation Menu | 左侧菜单 / 顶部菜单 |
| Authentication | 登录认证 |
| Authorization | 权限控制 |
| Application Items | 应用级变量 |
| Static Application Files | 静态文件 |

---

## 3. 页面 Page 的组成

一个 APEX 页面通常包含：

```text
Page
├── Pre-Rendering
│   ├── Before Header Process
│   └── Computation
├── Body
│   ├── Regions
│   ├── Items
│   ├── Buttons
│   └── Dynamic Actions
├── Processing
│   ├── Validations
│   ├── Processes
│   └── Branches
└── Post-Rendering
```

图示：

![APEX 页面生命周期](images/apex-page-lifecycle.svg)

### 3.1 Pre-Rendering

页面显示前执行。

常用于：

- 初始化页面项
- 查询默认值
- 判断权限

### 3.2 Body

页面显示主体。

包含：

- Region
- Item
- Button
- Report
- Form

### 3.3 Processing

提交页面后执行。

常用于：

- Insert
- Update
- Delete
- Validation
- Branch 跳转

---

## 4. Region 区域详解

Region 是页面上的内容容器。

常见 Region 类型：

| Region 类型 | 用途 |
|---|---|
| Static Content | 静态文字、HTML |
| Classic Report | 传统报表 |
| Interactive Report | 交互式报表 |
| Interactive Grid | 可编辑表格 |
| Form | 表单 |
| Chart | 图表 |
| Cards | 卡片 |
| Faceted Search | 筛选搜索 |
| Breadcrumb | 面包屑 |

### 4.1 Region 常用属性

| 属性 | 说明 |
|---|---|
| Title | 区域标题 |
| Type | 区域类型 |
| Source | SQL / PL/SQL / Static HTML |
| Template | 外观模板 |
| Server-side Condition | 服务端显示条件 |
| Authorization Scheme | 权限控制 |
| Static ID | 前端 JS/CSS 定位 ID |

### 4.2 Static ID

如果需要通过 JavaScript 刷新某个 Region，建议设置 Static ID：

```text
EMP_DETAIL
```

刷新代码：

```javascript
apex.region("EMP_DETAIL").refresh();
```

---

## 5. 报表类型完整说明

APEX 常用报表主要有 4 类：

| 报表类型 | 适合场景 | 是否支持用户自定义筛选 | 是否支持编辑 |
|---|---|---:|---:|
| Classic Report | 简单查询、按钮列、HTML 自定义 | 较弱 | 否 |
| Interactive Report | 用户自定义筛选、排序、下载 | 强 | 否 |
| Interactive Grid | 表格编辑、批量新增修改删除 | 强 | 是 |
| Cards | 图片卡片、移动端列表 | 中 | 否 |

图示：

![APEX 报表类型](images/apex-report-types.svg)

### 5.1 Classic Report 传统报表

特点：

- SQL 简单直接
- 适合自定义按钮列
- 适合配合 Dynamic Action
- HTML 控制度高

示例：

```sql
select empno,
       ename,
       job,
       sal,
       '<a href="javascript:void(0);" class="js-delete-emp" data-empno="' || empno || '">delete</a>' as del
  from emp
```

注意：

如果 SQL 里拼 HTML，列属性必须设置：

```text
Escape Special Characters = No
```

### 5.2 Interactive Report 交互式报表

特点：

- 用户可自行筛选
- 可排序、隐藏列、聚合、下载
- 适合查询型页面
- 不适合复杂行内编辑

适合：

- 员工查询
- 订单查询
- 日志查询

### 5.3 Interactive Grid 交互式表格

特点：

- 支持单元格编辑
- 支持新增、修改、删除
- 支持多行选择
- 适合批量维护数据

适合：

- 明细表维护
- 参数表维护
- 订单行编辑

常用设置：

| 属性 | 说明 |
|---|---|
| Editable | 是否可编辑 |
| Allowed Operations | 允许新增/修改/删除 |
| Primary Key Column | 主键列 |
| Row Selector | 行选择 |
| Toolbar | 工具栏 |

### 5.4 Cards 卡片报表

适合：

- 商品列表
- 图片列表
- 移动端展示
- 概览页面

---

## 6. 报表列 Columns 属性详解

每个报表列都有自己的属性。

### 6.1 Identification

| 属性 | 说明 |
|---|---|
| Column Name | SQL 字段名 |
| Type | 列显示类型 |
| Heading | 表头名称 |

### 6.2 Type 列类型

常见类型：

| Type | 说明 |
|---|---|
| Plain Text | 普通文本 |
| Hidden | 隐藏列 |
| Link | 链接列 |
| HTML Expression | HTML 表达式 |
| Percent Graph | 百分比图 |
| Download BLOB | 下载文件 |

### 6.3 Heading 表头

例如：

```text
Empno
Ename
Hiredate
Dept No
```

### 6.4 Escape Special Characters

非常重要。

| 值 | 说明 |
|---|---|
| Yes | HTML 会被转义，安全 |
| No | HTML 会被浏览器解析 |

如果 SQL 返回：

```html
<a href="javascript:void(0)">delete</a>
```

需要设置：

```text
Escape Special Characters = No
```

否则页面会直接显示 HTML 字符串。

### 6.5 Link 链接列

常用于详情、编辑、删除按钮。

#### Link Text

```text
Edit
Delete
#ENAME#
```

#### Target

可以设置：

```text
Page in this Application
URL
javascript:void(0)
```

#### Link Attributes

常用于传递行数据：

```text
class="js-delete-detail" data-empno="#EMPNO#" data-detail-id="#DETAIL_ID#"
```

JavaScript 获取：

```javascript
var empno = this.triggeringElement.getAttribute("data-empno");
var detailId = this.triggeringElement.getAttribute("data-detail-id");
```

### 6.6 Format Mask 格式化

日期：

```text
YYYY-MM-DD
YYYY-MM-DD HH24:MI:SS
```

数字：

```text
999G999G999D00
```

金额：

```text
FML999G999G999D00
```

### 6.7 Alignment 对齐

| 类型 | 建议 |
|---|---|
| 数字 | Right |
| 文本 | Left |
| 日期 | Center |
| 操作按钮 | Center |

### 6.8 隐藏列

如果报表需要用 `DETAIL_ID` 删除，但不想显示：

```text
Column Type = Hidden
```

或在报表属性里将列隐藏。

---

## 7. 页面项 Page Items 属性详解

Page Item 是页面上的输入项。

命名通常是：

```text
P页面号_字段名
```

例如：

```text
P15_EMPNO
P15_ENAME
P15_DEPTNO
P15_DELETE_DETAIL_ID
```

### 7.1 常见 Item 类型

| 类型 | 用途 |
|---|---|
| Text Field | 文本输入 |
| Number Field | 数字输入 |
| Date Picker | 日期选择 |
| Select List | 下拉框 |
| Popup LOV | 弹窗 LOV |
| Hidden | 隐藏项 |
| Display Only | 只显示 |
| Textarea | 多行文本 |
| Checkbox | 复选框 |
| Radio Group | 单选 |
| File Browse | 文件上传 |

### 7.2 Identification

| 属性 | 说明 |
|---|---|
| Name | 页面项名称 |
| Type | 页面项类型 |
| Label | 显示标签 |

### 7.3 Source

常用 Source Type：

| Source Type | 说明 |
|---|---|
| Database Column | 表单自动绑定表字段 |
| SQL Query | SQL 查询 |
| PL/SQL Expression | PL/SQL 表达式 |
| Static Value | 固定值 |
| Item | 来自其他 Item |

### 7.4 Default 默认值

例如新增页面默认当前日期：

```sql
sysdate
```

类型选择：

```text
SQL Expression
```

### 7.5 Session State

APEX 的页面项值会存在 Session State。

常见问题：

- 页面上看得到值，但刷新 Region 后后台拿不到
- Dynamic Action 设置了值，但 Process 里取不到

解决：

在 Dynamic Action 或 Region 中设置：

```text
Items to Submit
```

例如：

```text
P15_EMPNO,P15_DELETE_DETAIL_ID
```

### 7.6 Value Protected

如果页面项由前端修改，可能遇到 Session State Protection 错误。

对于需要 JS 设置的 Hidden Item，可以根据安全需求检查：

```text
Value Protected
```

不要随意关闭保护，除非你理解安全影响。

---

## 8. LOV 下拉框 / Popup LOV

LOV 全称 List of Values。

常见场景：

- 部门下拉
- 员工经理选择
- 状态选择

### 8.1 LOV SQL 标准格式

APEX LOV 通常要求：

```sql
select display_value,
       return_value
  from table_name
```

例如部门：

```sql
select deptno || ' - ' || dname as display_value,
       deptno as return_value
  from dept
 order by deptno
```

显示：

```text
10 - ACCOUNTING
20 - RESEARCH
30 - SALES
40 - OPERATIONS
```

实际保存：

```text
10
20
30
40
```

### 8.2 常见错误：ORA-01722 invalid number

错误原因：

数字字段返回了文字。

错误示例：

```sql
select deptno,
       dname
  from dept
```

如果 `P7_DEPT_NO` 是数字项，第二列返回 `DNAME`，就可能报：

```text
ORA-01722: invalid number
```

正确：

```sql
select dname,
       deptno
  from dept
```

### 8.3 Popup LOV

适合数据较多时使用。

常用属性：

| 属性 | 说明 |
|---|---|
| Display As | Inline Popup / Modal Dialog |
| Initial Fetch | 初始是否加载 |
| Minimum Characters | 输入几个字符后查询 |
| Match Type | Contains / Starts With |
| Display Extra Values | 是否显示非 LOV 值 |

### 8.4 Cascading LOV 联动 LOV

例如先选部门，再选员工：

员工 LOV：

```sql
select ename,
       empno
  from emp
 where deptno = :P7_DEPTNO
 order by ename
```

设置：

```text
Cascading LOV Parent Item(s) = P7_DEPTNO
Items to Submit = P7_DEPTNO
```

---

## 9. 按钮 Button 设计

### 9.1 常见按钮类型

| 按钮 | 用途 |
|---|---|
| Query | 查询 |
| Add | 新增 |
| Save | 保存 |
| Delete | 删除 |
| Cancel | 取消 |
| Close | 关闭 Dialog |

### 9.2 Button Action

| Action | 说明 |
|---|---|
| Submit Page | 提交页面 |
| Redirect to Page | 跳转页面 |
| Defined by Dynamic Action | 由动态动作控制 |

### 9.3 按钮传参到新增页

例如 Page 7 选择了部门 `P7_DEPT_NO`，打开 Page 27 新增员工：

```text
Target Page: 27
Set Items:
P27_DEPTNO = &P7_DEPT_NO.
```

---

## 10. Dynamic Action 动态动作

Dynamic Action 是前端事件处理机制。

可以理解为：

```text
当某个事件发生
    如果条件满足
        执行动作 1
        执行动作 2
        执行动作 3
```

图示：

![APEX 动态动作流程](images/apex-dynamic-action-flow.svg)

### 10.1 常见事件

| Event | 说明 |
|---|---|
| Click | 点击 |
| Change | 值改变 |
| Page Load | 页面加载 |
| Dialog Closed | 弹窗关闭 |
| Refresh | 刷新 |

### 10.2 常见 True Action

| Action | 用途 |
|---|---|
| Execute JavaScript Code | 执行 JS |
| Execute Server-side Code | 执行 PL/SQL |
| Refresh | 刷新 Region |
| Set Value | 设置值 |
| Show / Hide | 显示隐藏 |
| Enable / Disable | 启用禁用 |
| Submit Page | 提交页面 |

### 10.3 删除明细行示例

报表 Link Attributes：

```text
class="js-delete-detail" data-empno="#EMPNO#" data-detail-id="#DETAIL_ID#"
```

Dynamic Action：

```text
Event: Click
Selection Type: jQuery Selector
jQuery Selector: .js-delete-detail
Event Scope: Dynamic
```

JavaScript：

```javascript
var el = this.triggeringElement;
var empno = el.getAttribute("data-empno");
var detailId = el.getAttribute("data-detail-id");

if (!empno || !detailId) {
    alert("没有获取到 EMPNO 或 DETAIL_ID");
    this.cancel = true;
    return false;
}

if (!confirm("确定删除员工号 " + empno + " 的明细 " + detailId + " 吗？")) {
    this.cancel = true;
    return false;
}

apex.item("P15_DELETE_EMPNO").setValue(empno);
apex.item("P15_DELETE_DETAIL_ID").setValue(detailId);
```

Execute Server-side Code：

```plsql
begin
    delete from emp_detail
     where empno = :P15_DELETE_EMPNO
       and detail_id = :P15_DELETE_DETAIL_ID;

    :P15_DELETE_EMPNO := null;
    :P15_DELETE_DETAIL_ID := null;
end;
```

Items to Submit：

```text
P15_DELETE_EMPNO,P15_DELETE_DETAIL_ID
```

之后 Refresh：

```text
Selection Type: Region
Region: EMP_DETAIL
```

---

## 11. Process 流程 / PL/SQL 处理

Process 是页面提交或 Ajax 动作时执行的后端逻辑。

### 11.1 Process 执行点

| 执行点 | 说明 |
|---|---|
| Before Header | 页面渲染前 |
| After Submit | 页面提交后 |
| Ajax Callback | Ajax 调用 |

### 11.2 Insert 示例

```plsql
begin
    insert into emp (
        empno,
        ename,
        job,
        mgr,
        hiredate,
        sal,
        comm,
        deptno
    ) values (
        :P27_EMPNO,
        :P27_ENAME,
        :P27_JOB,
        :P27_MGR,
        :P27_HIREDATE,
        :P27_SAL,
        :P27_COMM,
        :P27_DEPTNO
    );
end;
```

### 11.3 Update 示例

```plsql
begin
    update emp
       set ename = :P15_ENAME,
           job = :P15_JOB,
           mgr = :P15_MGR,
           hiredate = :P15_HIREDATE,
           sal = :P15_SAL,
           comm = :P15_COMM,
           deptno = :P15_DEPTNO
     where empno = :P15_EMPNO;
end;
```

### 11.4 Delete 示例

```plsql
begin
    delete from emp_detail
     where detail_id = :P15_DELETE_DETAIL_ID;
end;
```

### 11.5 Commit

APEX 页面处理通常会自动提交。

一般不建议随意写：

```plsql
commit;
```

除非你非常清楚事务边界。

---

## 12. Validation 验证

Validation 用于提交前检查数据。

### 12.1 必填验证

Item 属性：

```text
Value Required = Yes
```

### 12.2 SQL 验证

例如 EMPNO 不允许重复：

```sql
select 1
  from emp
 where empno = :P27_EMPNO
```

Validation 类型选择：

```text
No Rows Returned
```

### 12.3 PL/SQL Function Body 验证

```plsql
begin
    return :P27_SAL >= 0;
end;
```

错误信息：

```text
工资不能小于 0
```

---

## 13. 页面跳转与传参

### 13.1 URL 基本格式

APEX URL 常见格式：

```text
f?p=APP_ID:PAGE_ID:SESSION:REQUEST:DEBUG:CLEAR_CACHE:ITEM_NAMES:ITEM_VALUES
```

### 13.2 页面按钮传参

从 Page 7 到 Page 27：

```text
Set Items:
P27_DEPTNO = &P7_DEPT_NO.
```

### 13.3 报表链接传参

编辑员工：

```text
Target Page: 15
Set Items:
P15_EMPNO = #EMPNO#
```

### 13.4 Dialog 关闭后刷新父页面

Dynamic Action：

```text
Event: Dialog Closed
True Action: Refresh
Region: EMP_REPORT
```

---

## 14. 主从表页面开发

主从表是企业系统最常见结构。

例如：

```text
EMP 主表
EMP_DETAIL 从表
```

关系：

```text
EMP.EMPNO = EMP_DETAIL.EMPNO
```

### 14.1 主表表单

页面项：

```text
P15_EMPNO
P15_ENAME
P15_JOB
P15_DEPTNO
```

### 14.2 从表报表

SQL：

```sql
select detail_id,
       empno,
       address,
       phone,
       email,
       emergency_contact,
       emergency_phone,
       education,
       marital_status,
       create_date,
       update_date,
       'delete' as del
  from emp_detail
 where empno = :P15_EMPNO
```

Region 属性：

```text
Page Items to Submit = P15_EMPNO
```

### 14.3 删除从表单行

不要把 `P15_DELETE_DETAIL_ID` 放到从表查询条件里。

错误：

```sql
where empno = :P15_EMPNO
  and detail_id = :P15_DELETE_DETAIL_ID
```

原因：

删除后 `P15_DELETE_DETAIL_ID` 仍然可能保留刚删除的值，刷新后就查不到任何数据。

正确：

```sql
where empno = :P15_EMPNO
```

`DETAIL_ID` 只用于 Delete Process。

---

## 15. 权限、安全与防注入

### 15.1 SQL 绑定变量

推荐：

```sql
select *
  from emp
 where empno = :P15_EMPNO
```

不要拼接用户输入：

```plsql
'select * from emp where empno = ' || :P15_EMPNO
```

### 15.2 HTML 转义

默认：

```text
Escape Special Characters = Yes
```

只有确定字段安全时才设为 No。

### 15.3 Authorization Scheme

用于控制页面、按钮、Region 是否可见/可用。

例如：

```plsql
return :APP_USER in ('ADMIN', 'MANAGER');
```

### 15.4 不信任前端隐藏项

Hidden Item 可以被浏览器修改。

后端删除、更新时仍需校验权限：

```plsql
delete from emp_detail d
 where d.detail_id = :P15_DELETE_DETAIL_ID
   and exists (
       select 1
         from emp e
        where e.empno = d.empno
          and e.owner_user = :APP_USER
   );
```

---

## 16. 调试与常见错误

### 16.1 开启 Debug

页面底部开发者工具栏点击：

```text
Debug
```

或 URL 中开启 Debug。

### 16.2 查看 Session State

开发者工具栏：

```text
Session
```

检查：

```text
P15_EMPNO
P15_DELETE_DETAIL_ID
P7_DEPT_NO
```

### 16.3 ORA-01722 invalid number

原因：

- 数字字段收到非数字
- LOV 返回值写错
- where 条件中隐式转换失败

解决：

- 检查 LOV 第二列是否是数字
- 检查 Session State 是否残留文字
- 清 Page Cache

### 16.4 删除后报表为空

常见原因：

- 报表 SQL 错误使用了删除用隐藏项
- Region 没有设置 Page Items to Submit
- 主键 Item 被清空

检查：

```text
Region -> Source -> Page Items to Submit
```

应包含：

```text
P15_EMPNO
```

### 16.5 Dynamic Action 取不到 data 属性

Link Attributes：

```text
class="js-delete-detail" data-empno="#EMPNO#" data-detail-id="#DETAIL_ID#"
```

JS：

```javascript
var empno = this.triggeringElement.getAttribute("data-empno");
```

注意 HTML 属性名会转成小写。

---

## 17. 开发规范与命名建议

### 17.1 页面命名

| 页面 | 命名 |
|---|---|
| 查询页 | EMP_QUERY |
| 新增页 | EMP_ADD |
| 编辑页 | EMP_EDIT |
| 明细页 | EMP_DETAIL |

### 17.2 Item 命名

```text
P页面号_字段名
```

示例：

```text
P15_EMPNO
P15_ENAME
P15_DEPTNO
P15_DELETE_DETAIL_ID
```

### 17.3 Region Static ID

建议使用大写英文：

```text
EMP_REPORT
EMP_DETAIL
QUERY_REGION
```

### 17.4 JS Class 命名

建议加前缀：

```text
js-delete-detail
js-open-dialog
js-refresh-report
```

---

## 18. 常用代码模板

### 18.1 日期格式化

报表列 Format Mask：

```text
YYYY-MM-DD
```

SQL：

```sql
to_char(hiredate, 'YYYY-MM-DD') as hiredate
```

### 18.2 Checkbox 列

Classic Report：

```sql
select apex_item.checkbox2(
           p_idx   => 1,
           p_value => empno
       ) as selected,
       empno,
       ename
  from emp
```

处理选中值：

```plsql
begin
    for i in 1 .. apex_application.g_f01.count loop
        delete from emp
         where empno = apex_application.g_f01(i);
    end loop;
end;
```

### 18.3 查询按钮

报表 SQL：

```sql
select *
  from emp
 where (:P7_DEPTNO is null or deptno = :P7_DEPTNO)
```

Query 按钮 Dynamic Action：

```text
True Action: Refresh
Region: EMP_REPORT
```

Region:

```text
Page Items to Submit = P7_DEPTNO
```

### 18.4 新增页默认带入部门

Page 7 Add Button：

```text
Set Items:
P27_DEPTNO = &P7_DEPTNO.
```

### 18.5 删除按钮

Link Attributes：

```text
class="js-delete-detail" data-detail-id="#DETAIL_ID#"
```

JS：

```javascript
var detailId = this.triggeringElement.getAttribute("data-detail-id");

if (!confirm("确定删除？")) {
    this.cancel = true;
    return false;
}

apex.item("P15_DELETE_DETAIL_ID").setValue(detailId);
```

PL/SQL：

```plsql
begin
    delete from emp_detail
     where detail_id = :P15_DELETE_DETAIL_ID;

    :P15_DELETE_DETAIL_ID := null;
end;
```

---

## 结语

APEX 开发的核心是：

```text
SQL 查询数据
Page Item 保存状态
Dynamic Action 处理前端交互
Process 执行业务逻辑
Region Refresh 更新页面
```

只要理解 **Session State、Items to Submit、LOV 返回值、Region 刷新、Process 执行顺序**，大多数 APEX 问题都可以定位并解决。

