← [上一页: 4.5.5 EpRemove 删除设备](CloudAPI-4.5.5-EpRemove-删除设备) | [下一页: 4.5.7 EpGet 获取指定设备信息](CloudAPI-4.5.7-EpGet-获取指定设备信息)

---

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


---

← [上一页: 4.5.5 EpRemove 删除设备](CloudAPI-4.5.5-EpRemove-删除设备) | [下一页: 4.5.7 EpGet 获取指定设备信息](CloudAPI-4.5.7-EpGet-获取指定设备信息)

[📋 返回目录](Home)