← [上一页: 7.5.事件格式](CloudAPI-7.5.事件格式) | [下一页: 设备上线事件](DeviceSpec-设备上线事件)

---

# 7.6.事件数据信息

事件内容属性如下：

| 字段名称    | 类型     | 描述                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
|:--------|:-------|:------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| userid  | string | 用户ID                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                          |
| agt     | string | 智慧中心id                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                        |
| me      | string | 终端设备id<br/>当为智慧中心级别事件则其值不存在；当为AI类型事件其值表示的是AI的id；                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| idx     | string | 终端设备IO指示。根据设备类型不同，其内容不一样。与设备属性的DevType对应，比如L1，O等。idx="s"是特殊的类型，需要查看其它属性做进一步的判断。如果有info字段则需要参考info信息做进一步处理，例如设备添加，设备删除，设备名称修改，AI添加/删除/变化等特定事件；否则即为设备/智慧中心上下线。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                  |
| devtype | string | 设备类型<br/>当为智慧中心事件则其值固定为"agt"；<br/>当为AI类型事件则其值固定为"ai"；<br/>注：当devtype等于'elog"则为特殊的事件，具体内容需要参考事件体内的elog属性(属性值为对象类型)。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| fullCls | string | 包含设备版本号的完整设备类型                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| type    | int32  | 终端设备IO值类型，含义同设备属性定义，当idx="s"标识特殊事件的时候，其值无效                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| val     | int32  | 终端设备IO值，含义同设备属性定义，当idx="s"标识特殊事件的时候，其值无效                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| v       | float  | 真实有效值。在idx!="s"情况下，其值是val值的真实友好值，例如温度变化事件，val=230，v=23.0，表示温度值是23.0摄氏度，在idx="s"情况下，其值是特定的值，具体如下：<br/>设备上线，其值=1；设备下线，其值=2；                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
| ts      | int64  | 事件发生UTC时间，从1970.1.1到现在的毫秒数                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                    |
| info    | string | 事件扩展信息，其值有："add"，"del"，"name"，"ioname"，"full"，"chg"等。<br/>add：标识是设备/智慧中心/AI的添加事件；<br/>del：标识是设备/智慧中心/AI的删除事件；<br/>name：标识是设备名称修改的事件；<br/>ioname：标识是设备IO名称修改的事件；<br/>full：标识是智慧中心全量同步的事件；<br/>chg：标识是AI的修改事件，包括名称，状态，配置；                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
| name    | string | 仅在名称修改事件有效，包括设备名称/设备IO名称/AI名称的修改事件，既info="name"或info="ioname"或info="chg"。指示新的名称。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              |
| io      | string | 仅在设备IO名称修改事件有效，既info="ioname"。指示设备的哪个IO发生名称变更。                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                |
| stat    | int32  | 仅AI事件有效，标识AI的状态发生变更<br/>stat=0 表示AI处于初始态；<br/>stat=3 表示AI正在运行；<br/>stat=4表示AI运行完成；                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                            |
| cmdlist | bool   | 仅AI事件有效，为True标识AI的配置发生变更                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                      |
| elog    | object | 安防事件内容，具体属性定义如下：<br/>**告警级别：**<br/>-3:RED -2:YELLOW -1:GREEN -0:N/A<br/>**事件类别(category)：**<br/>•cgy：string，事件类别<br/>&emsp;-"sys": System<br/>&emsp;-"alm": Alarm<br/>&emsp;-"nty": Notification<br/>&emsp;-"msg": Message<br/>**事件类型(class)：**<br/>•cls：string，事件类型<br/>&emsp;-"arm"：布防操作<br/>&emsp;-"disarm"：撤防操作<br/>&emsp;-"home"：在家操作<br/>&emsp;-"alarm"：告警操作<br/>&emsp;-"m"：指示触发的是MotionIO<br/>&emsp;-"TR"：指示触发的是TRIO<br/>&emsp;-"A"：指示触发的是ALARMIO<br/>&emsp;-"open"：KeyPad用户开锁<br/>&emsp;-"add[nfc]"：添加KeyPad NFC卡用户<br/>&emsp;-"add[key]"：添加KeyPad密码用户<br/>&emsp;-"auth[admin]"：KeyPad管理员认证<br/>&emsp;-"fail"：KeyPad认证失败操作<br/>&emsp;-"errlock"：KeyPad输入错误锁定/解锁<br/>&emsp;-其它IO：指示防区内其它设备IO触发事件<br/>**其他属性：**<br/>•obj：string，相关涉及对象，具体参考elog场景定义举例<br/>•info：string，"0"通常表示成功，"1"通常表示失败<br/>•lc：string，对应的防区ID，格式为"${AGT}/me/lc"<br/>•lvl：int32，事件告警级别，值越大级别越高，越应该重视 |

场景定义举例：IO变化事件有效字段：userid,agt,me,idx,devtype,type,val,v,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "me": "2ad5",
    "idx": "L1",
    "type": 129,
    "val": 1,
    "devtype": "SL_SW_RC",
    "ts": 1521455567867
  },
  "id": 1
}
```

例如环境感应器湿度变化事件

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "me": "2aca",
    "idx": "H",
    "type": 95,
    "val": 462,
    "v": 46.2,
    "devtype": "SL_SC_THL",
    "ts": 1521532876138
  },
  "id": 1
}
```

## 设备上线事件

有效字段：userid,agt,me,idx="s",devtype,v=1,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "me": "2aca",
    "idx": "s",
    "devtype": "SL_SF_IF3",
    "v": 1,
    "ts": 1521532876138
  },
  "id": 1
}
```

## 设备离线事件

有效字段：userid,agt,me,idx="s",devtype,v=2,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "me": "2aca",
    "idx": "s",
    "devtype": "SL_SF_IF3",
    "v": 2,
    "ts": 1521532876138
  },
  "id": 1
}
```

## 设备名称修改事件

有效字段：userid,agt,me,idx="s",devtype,info="name",name,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "me": "2aca",
    "idx": "s",
    "info": "name",
    "name": "NEW_NAME",
    "devtype": "SL_SF_IF3",
    "ts": 1521532876138
  },
  "id": 1
}
```

## IO名称修改事件

有效字段：userid,agt,me,idx="s",devtype,info="ioname",name,io,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "me": "2aca",
    "idx": "s",
    "info": "ioname",
    "name": "NEW_IO_NAME",
    "io": "L2",
    "devtype": "SL_SF_IF3",
    "ts": 1521532876138
  },
  "id": 1
}
```

## 设备添加事件

有效字段：userid,agt,me,idx="s",devtype,info="add",v=0,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "me": "2aca",
    "idx": "s",
    "info": "add",
    "devtype": "SL_SF_IF3",
    "v": 0,
    "ts": 1521532876138
  },
  "id": 1
}
```

## 设备删除事件

有效字段：userid,agt,me,idx="s",devtype,info="del",v=-1,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "me": "2aca",
    "idx": "s",
    "info": "del",
    "devtype": "SL_SF_IF3",
    "v": -1,
    "ts": 1521532876138
  },
  "id": 1
}
```

## 智慧中心添加事件

有效字段：userid,agt,idx="s",devtype="agt",info="add",v=0,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "idx": "s",
    "info": "add",
    "devtype": "agt",
    "v": 0,
    "ts": 1521532876138
  },
  "id": 1
}
```

## 智慧中心删除事件

有效字段：userid,agt,idx="s",devtype="agt",info="del",v=-1,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "idx": "s",
    "info": "del",
    "devtype": "agt",
    "v": -1,
    "ts": 1521532876138
  },
  "id": 1
}
```

## 智慧中心上线事件

有效字段：userid,agt,idx="s",devtype="agt",v=1,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "idx": "s",
    "devtype": "agt",
    "v": 1,
    "ts": 1521532876138
  },
  "id": 1
}
```

## 智慧中心离线事件

有效字段：userid,agt,idx="s",devtype="agt",v=2,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "idx": "s",
    "devtype": "agt",
    "v": 2,
    "ts": 1521532876138
  },
  "id": 1
}
```

## 智慧中心全量同步事件

有效字段：userid,agt,idx="s",devtype="agt",info="full",ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "idx": "s",
    "info": "full",
    "devtype": "agt",
    "ts": 1521532876138
  },
  "id": 1
}
```

## AI添加事件

有效字段：userid,agt,me,idx="s",devtype="ai",info="add",v=0,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "me": "Al1544609170",
    "idx": "s",
    "info": "add",
    "devtype": "ai",
    "v": 0,
    "ts": 1544609170932
  },
  "id": 1
}
```

## AI删除事件

有效字段：userid,agt,me,idx="s",devtype="ai",info="del",v=-1,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "me": "Al1544609170",
    "idx": "s",
    "info": "del",
    "devtype": "ai",
    "v": -1,
    "ts": 1544609265325
  },
  "id": 1
}
```

## AI变化事件-修改名称

有效字段：userid,agt,me,idx="s",devtype="ai",info="chg",name,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "me": "Al1544609170",
    "idx": "s",
    "info": "chg",
    "devtype": "ai",
    "name": "NewName",
    "ts": 1544609265325
  },
  "id": 1
}
```

## AI变化事件-修改配置

有效字段：userid,agt,me,idx="s",devtype="ai",info="chg",cmdlist,ts

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "me": "Al1544609170",
    "idx": "s",
    "info": "chg",
    "devtype": "ai",
    "cmdlist": true,
    "ts": 1544609265325
  },
  "id": 1
}
```

```json
{
  "type": "io",
  "msg": {
    "userid": "10001",
    "agt": "A3EAAABtAEwQRzMoNjg5NA",
    "me": "Al1544609170",
    "idx": "s",
    "info": "chg",
    "devtype": "ai",
    "stat": 3,
    "ts": 1544609265325
  },
  "id": 1
}
```


---

← [上一页: 7.5.事件格式](CloudAPI-7.5.事件格式) | [下一页: 设备上线事件](DeviceSpec-设备上线事件)

[📋 返回目录](Home)