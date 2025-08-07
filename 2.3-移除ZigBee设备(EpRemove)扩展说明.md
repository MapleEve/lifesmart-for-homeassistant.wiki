← [上一页: 2.2.3 范例](ZigBee-2.2.3-范例) | [下一页: 2.3.1 请求定义](ZigBee-2.3.1-请求定义)

---

## 2.3 移除ZigBee设备(EpRemove)扩展说明

我们需要使用EpRemove命令的扩展参数 optarg。

### 2.3.1 请求定义

| Type                | Definition       | Must | Description                                      |
|:--------------------|:-----------------|:-----|:-------------------------------------------------|
| Interface Name      | EpRemove         |      | 删除设备                                             |
| Partial URL         | api.EpRemove     | Y    |                                                  |
| Data Format         | application/json | Y    |                                                  |
| Request Type        | HTTP POST        | Y    | 请求类型                                             |
| **Request Content** | **system**       |      |                                                  |
|                     | `ver`            | Y    | 1.0                                              |
|                     | `lang`           | Y    | en                                               |
|                     | `sign`           | Y    | 签名值                                              |
|                     | `userid`         | Y    | User ID                                          |
|                     | `appkey`         | Y    | appkey                                           |
|                     | `did`            | O    | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                  |
|                     | `time`           | Y    | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                     |
|                     | **method**       | Y    | EpRemove                                         |
|                     | **params**       |      |                                                  |
|                     | `agt`            | Y    | 欲删除设备的智慧中心Id                                     |
|                     | `me`             | Y    | 欲删除设备的me                                         |
|                     | `optarg`         | O    | 删除设备额外参数，这是一个可选的、高级的选项。见后面描述。数据类型是JSON对象的序列化字符串。 |
|                     | **id**           | Y    | 消息id号                                            |

### 2.3.2 扩展参数(optarg)说明

optarg参数是删除设备的额外参数，ZigBee设备需要使用optarg才能完成删除。

#### optarg关于ZigBee设备属性定义如下

- **cls**: 必须为 "ZG" ，指明待删除的是ZigBee设备。
- **period**: 指明调用超时时间，number类型，缺省为30秒，最大值为60秒。

注意：添加是耗时操作，HTTP Client调用必须也设置足够的调用超时时间，否则HTTP调用会提早返回超时错误，导致移除ZigBee设备不能成功。

- **idx**: ZigBee设备的nodeId，若提供了idx则会使用idx属性，否则会使用me属性确定是哪个ZigBee设备。也即是idx属性的优先级高于me属性。关于me与idx请参考
  2.1.3 动作(act)定义 部分说明。

### 2.3.3 范例

#### 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
did为DID_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；

请求地址：

svrurl+PartialURL(svrurl以实际用户所在区域SvcURL为准)，例如：

https://{your-region-api-service}/app/api.EpRemove

#### 请求信息：

```json
{
  "id": 10014,
  "method": "EpRemove",
  "system": {
    "ver": "1.0",
    "lang": "zh",
    "sign": "SIGN_XXXXXXXX",
    "userid": "1111111",
    "appkey": "APPKEY_XXXXXXXX",
    "did": "DID_XXXXXXXX",
    "time": 1541398596
  },
  "params": {
    "agt": "A3MAAABPADIQRzUwNTE5Mw",
    "me": "6df0",
    "optarg": "{\"cls\": \"ZG\", \"exarg\": {\"period\": 60}}"
  }
}
```

#### 签名原始字符串为：

```
method:EpRemove,agt:A3MAAABPADIQRzUwNTE5Mw,me:6df0,optarg:"{\"cls\":\"ZG\",\"exarg\":{\"period\":60}}",time:1501151764,userid:111111,usertoken:USERTOKEN_XXXXXXXX,appkey:APPKEY_XXXXXXXX,apptoken:APPTOKEN_XXXXXXXX
```

#### 回复信息：

若执行成功则返回：

```json
{
  "id": 10014,
  "code": 0,
  "message": "success"
}
```

若失败则返回：

```json
{
  "id": 10014,
  "code": "ErrCode",
  "message": "ErrMessage"
}
```


---

← [上一页: 2.2.3 范例](ZigBee-2.2.3-范例) | [下一页: 2.3.1 请求定义](ZigBee-2.3.1-请求定义)

[📋 返回目录](Home)