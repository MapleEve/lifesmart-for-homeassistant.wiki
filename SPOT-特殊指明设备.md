← [上一页: 恆星/辰星/极星开关/开关伴侣系列](DeviceSpec-恆星辰星极星开关开关伴侣系列) | [下一页: 4.5.5 EpRemove 删除设备](CloudAPI-4.5.5-EpRemove-删除设备)

---

## 特殊指明设备

有些设备在对码的时候必须指明类型，以便API接口进行更好的添加操作，因此添加这些设备，请在optarg属性里面指明要添加的设备规格类型。

当前强制需要指明的设备规格有如下：

PSM：PSM系列SL_P_IR: SPOT (MINI)

我们以恒星开关为例，参数内容如下：

```json
{
  "cls": "SL_SW_ND1"
}
```

说明：其参数数据格式是JSON对象的序列化字符串，并且要参与方法签名中。

### 4.5.5 EpRemove 删除设备

#### 4.5.5.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                              |
|:--------------------|:-----------------|:---|:--------------------------------|
| Interface Name      | EpRemove         |    | 删除设备                            |
| Partial URL         | api.EpRemove     | Y  |                                 |
| Content Type        | application/json | Y  |                                 |
| HTTP Method         | POST             | Y  |                                 |
| **Request Content** | **system**       |    |                                 |
|                     | &emsp;`ver`      | Y  | 1.0                             |
|                     | &emsp;`lang`     | Y  | en                              |
|                     | &emsp;`sign`     | Y  | 签名值                             |
|                     | &emsp;`userid`   | Y  | User ID                         |
|                     | &emsp;`appkey`   | Y  | appkey                          |
|                     | &emsp;`did`      | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒    |
|                     | **method**       | Y  | EpRemove                        |
|                     | **params**       |    |                                 |
|                     | &emsp;`agt`      | Y  | 欲删除设备的agt，为EpGetAll返回时信息        |
|                     | &emsp;`me`       | Y  | 欲删除设备me，为EpGetAll返回时信息          |
|                     | **id**           | Y  | 消息id号                           |

#### 4.5.5.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

- 请求地址：svrurl+PartialURL，例如：

`https://api.ilifesmart.com/app/api.EpRemove`

##### 请求信息：

```json
{
  "id": 46,
  "method": "EpRemove",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447642457,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "A3EAAABdADQQxXxxxxxxXX",
    "me": "2832"
  }
}
```

##### 签名原始字符串：

```
method:EpRemove, agt:A3EAAABdADQQxxxxxxxxxX,me:2832, time:1447642457,userid:1111111,usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_XXXXXXXX, apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 46,
  "code": 0,
  "message": "success"
}
```

### 4.5.6 EpGetAll 获取所有设备信息

#### 4.5.6.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                                                                                                               |
|:--------------------|:-----------------|:---|:-----------------------------------------------------------------------------------------------------------------|
| Interface Name      | EpGetAll         |    | 查询该账户下授权给appkey的所有设备信息。设备信息不包括摄像头信息(若没有摄像头权限)。                                                                   |
| Partial URL         | api.EpGetAll     | Y  |                                                                                                                  |
| Content Type        | application/json | Y  |                                                                                                                  |
| HTTP Method         | POST             | Y  |                                                                                                                  |
| **Request Content** | **system**       |    |                                                                                                                  |
|                     | &emsp;`ver`      | Y  | 1.0                                                                                                              |
|                     | &emsp;`lang`     | Y  | en                                                                                                               |
|                     | &emsp;`sign`     | Y  | 签名值                                                                                                              |
|                     | &emsp;`userid`   | Y  | User ID                                                                                                          |
|                     | &emsp;`appkey`   | Y  | appkey                                                                                                           |
|                     | &emsp;`did`      | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                                                                                  |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                                                     |
|                     | **method**       | Y  | EpGetAll                                                                                                         |
|                     | **params**       |    |                                                                                                                  |
|                     | &emsp;`degree`   | N  | degree：查询返回的详细程度，若不提供则缺省为2。0：返回最基本的信息，包括agt,me,devtype,name,stat；1：返回data数据；2：返回agt_ver,lDbm,lHeart；3：返回agt_self |
|                     | **id**           | Y  | 消息id号                                                                                                            |

#### 4.5.6.2 范例

-

我们假定：appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

- 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.EpGetAll`

##### 请求信息：

```json
{
  "id": 144,
  "method": "EpGetAll",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447396020,
    "sign": "SIGN_xxxxxxxx"
  }
}
```

##### 签名原始字符串：

```
method:EpGetAll, time:1447395539, userid:1111111, usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx,apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 144,
  "code": 0,
  "message": [
    {
      "agt": "A3EAAABdADQQxxxxxxxxxx",
      "me": "2711",
      "devtype": "SL_SW_IF2",
      "name": "流光开关",
      "stat": 1,
      "data": {
        "L1": {
          "type": 129,
          "val": 1,
          "name": "客厅"
        },
        "L2": {
          "type": 128,
          "val": 0,
          "name": "餐厅"
        }
      },
      "lDbm": -35,
      "lHeart": 1539143970
    },
    {
      "agt": "AEAAABdADQQxxxxxxxxxx",
      "me": "2713",
      "devtype": "sL_LI_RGBw",
      "name": "智慧灯泡",
      "ext_loc": "{\"key\":\"Ls\",\"location\":\"HangZhou\"}",
      "stat": 1,
      "data": {
        "RGBw": {
          "type": 255,
          "val": 2147483648
        },
        "DYN": {
          "type": 254,
          "val": 0
        }
      },
      "lDbm": -46,
      "lHeart": 1539143970
    }
  ]
}
```

提示：若存在ext_loc属性则将返回ext_loc属性值。

### 4.5.7 EpGet 获取指定设备信息

#### 4.5.7.1 JSON请求数据格式

| 类型                  | 定义               | 必须 | 描述                              |
|:--------------------|:-----------------|:---|:--------------------------------|
| Interface Name      | EpGet            |    | 获取设备信息                          |
| Partial URL         | api.EpGet        | Y  |                                 |
| Content Type        | application/json | Y  |                                 |
| HTTP Method         | POST             | Y  |                                 |
| **Request Content** | **system**       |    |                                 |
|                     | &emsp;`ver`      | Y  | 1.0                             |
|                     | &emsp;`lang`     | Y  | en                              |
|                     | &emsp;`sign`     | Y  | 签名值                             |
|                     | &emsp;`userid`   | Y  | User ID                         |
|                     | &emsp;`appkey`   | Y  | appkey                          |
|                     | &emsp;`did`      | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id |
|                     | &emsp;`time`     | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒    |
|                     | **method**       | Y  | EpGet                           |
|                     | **params**       |    |                                 |
|                     | &emsp;`agt`      | Y  | 欲查询设备的agt，为EpGetAll返回时信息        |
|                     | &emsp;`me`       | Y  | 欲查询设备me，为EpGetAll返回时信息          |
|                     | **id**           | Y  | 消息id号                           |

#### 4.5.7.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.EpGet`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpGet",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447639497,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "A3EAAABdADQQxxxxxxxxxx",
    "me": "2711"
  }
}
```

##### 签名原始字符串：

```
method:EpGet, agt:A3EAAABdADQQxxxxxxxxxX,me:2711, time:1447639497,userid:1111111,usertoken:UsERToKEN_xxxxxxxx, appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_XXXXXXXX
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": [
    {
      "agt": "A3EAAABdADQQxxxxxxxxxx",
      "me": "2711",
      "devtype": "SL_Sw_IF2",
      "name": "流光开关",
      "stat": 1,
      "data": {
        "L1": {
          "type": 129,
          "val": 1,
          "name": "客厅"
        },
        "L2": {
          "type": 128,
          "val": 0,
          "name": "餐厅"
        }
      },
      "lDbm": -35,
      "lHeart": 1539143970
    }
  ]
}
```

### 4.5.8 EpSet 控制设备

#### 4.5.8.1 JSON请求数据格式

| 类型                  | 定义                  | 必须 | 描述                                                                          |
|:--------------------|:--------------------|:---|:----------------------------------------------------------------------------|
| Interface Name      | EpSet               |    | 控制设备                                                                        |
| Partial URL         | api.EpSet           | Y  |                                                                             |
| Content Type        | application/json    | Y  |                                                                             |
| HTTP Method         | POST                | Y  |                                                                             |
| **Request Content** | **system**          |    |                                                                             |
|                     | &emsp;`ver`         | Y  | 1.0                                                                         |
|                     | &emsp;`lang`        | Y  | en                                                                          |
|                     | &emsp;`sign`        | Y  | 签名值                                                                         |
|                     | &emsp;`userid`      | Y  | User ID                                                                     |
|                     | &emsp;`appkey`      | Y  | appkey                                                                      |
|                     | &emsp;`did`         | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                                             |
|                     | &emsp;`time`        | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                                |
|                     | **method**          | Y  | EpSet                                                                       |
|                     | **params**          |    |                                                                             |
|                     | &emsp;`agt`         | Y  | 欲设置设备的agt，为EpGetAll返回时信息                                                    |
|                     | &emsp;`me`          | Y  | 欲设置设备me，为EpGetAll返回时信息                                                      |
|                     | &emsp;`...`         | Y  | 根据不同设备传入不同参数，具体请见"智慧设备设置属性定义"                                               |
|                     | &emsp;`tag`         | O  | 控制设备的自定义标记串，可以不填写                                                           |
|                     | &emsp;`nonvolatile` | N  | 是否需要掉电后数据不丢失的设置。等于1表示需要。注意：仅有部分设备的属性支持这个功能。                                 |
|                     | &emsp;`bandResult`  | O  | 是否在命令执行完之后在回应(Response)消息里面携带IO口最新配置。等于1表示需要。注意：可能存在部分设备在执行完之后不支持返回IO口最新配置。 |
|                     | **id**              | Y  | 消息id号                                                                       |

#### 4.5.8.2 范例

-

我们假定：appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

- 请求地址：svrurl+PartialURL，例如：`https://api.ilifesmart.com/app/api.Epset`

##### 请求信息：

```json
{
  "id": 191,
  "method": "EpSet",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447640772,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "A3EAAABdADQQRzMONjg5NA",
    "me": "2832",
    "idx": "RGBW",
    "type": 128,
    "val": 0,
    "tag": "m"
  }
}
```

##### 签名原始字符串：

```
method:EpSet, agt:A3EAAABdADQQRzMoNjg5NA,idx:RGBW,me:2832, tag:m, type:128, val:0, time:1447640772, userid:1111111, usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

##### 回复信息：

```json
{
  "id": 191,
  "code": 0,
  "message": "success"
}
```


---

← [上一页: 恆星/辰星/极星开关/开关伴侣系列](DeviceSpec-恆星辰星极星开关开关伴侣系列) | [下一页: 4.5.5 EpRemove 删除设备](CloudAPI-4.5.5-EpRemove-删除设备)

[📋 返回目录](Home)