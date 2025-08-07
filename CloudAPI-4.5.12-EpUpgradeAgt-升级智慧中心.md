← [上一页: 4.5.11 SceneSet 触发场景](CloudAPI-4.5.11-SceneSet-触发场景) | [下一页: 4.5.13 EpRebootAgt 重启智慧中心](CloudAPI-4.5.13-EpRebootAgt-重启智慧中心)

---

### 4.5.12 EpUpgradeAgt 升级智慧中心

#### 4.5.12.1 JSON请求数据格式

| 类型                  | 定义                      | 必须 | 描述                                                                 |
|:--------------------|:------------------------|:---|:-------------------------------------------------------------------|
| Interface Name      | EpUpgradeAgt            |    | 升级智慧中心                                                             |
| Partial URL         | api.EpUpgradeAgt        | Y  |                                                                    |
| Content Type        | application/json        | Y  |                                                                    |
| HTTP Method         | POST                    | Y  |                                                                    |
| **Request Content** | **system**              |    |                                                                    |
|                     | &emsp;`ver`             | Y  | 1.0                                                                |
|                     | &emsp;`lang`            | Y  | en                                                                 |
|                     | &emsp;`sign`            | Y  | 签名值                                                                |
|                     | &emsp;`userid`          | Y  | User ID                                                            |
|                     | &emsp;`appkey`          | Y  | appkey                                                             |
|                     | &emsp;`did`             | O  | (可选)终端唯一id。如果在授权时填入了，此处必须填入相同id                                    |
|                     | &emsp;`time`            | Y  | UTC时间戳，自1970年1月1日起计算的时间，单位为秒                                       |
|                     | **method**              | Y  | EpUpgradeAgt                                                       |
|                     | **params**              |    |                                                                    |
|                     | &emsp;`agt`             | Y  | 欲操作的智慧中心ID                                                         |
|                     | &emsp;`httpUrl`         | O  | 采用HTTP方式升级提供可供下载的固件文件的URL，注意：固件文件名称必须以.tar.gz结尾。                   |
|                     | &emsp;`httpCertificate` | O  | 采用HTTP方式升级需要的安全摘要证书内容，如果采用HTTP方式升级，则该证书必须提供。注意：证书内容需要使用标准Base64编码。 |
|                     | &emsp;`reboot`          | O  | 是否在升级完成之后自动重启智慧中心，1表示需要，0表示不需要，缺省为1                                |
|                     | &emsp;`nonResp`         | O  | 是否不需要等待智慧中心执行完成，立即返回，1表示需要，0表示不需要，缺省为1                             |
|                     | **id**                  | Y  | 消息id号                                                              |

#### 4.5.12.2 范例

- 我们假定：

appkey为APPKEY_XXXXXXXX，实际需要填写真实数据；  
apptoken为APPTOKEN_XXXXXXXX，实际需要填写真实数据；  
usertoken为USERTOKEN_XXXXXXXX，实际需要填写真实数据；  
sign为SIGN_XXXXXXXX，实际需要填写真实签名数据；  
agt为AGT_XXXXXXXX，实际需要填写真实数据；

请求地址：svrurl+PartialURL，例如：

`https://api.ilifesmart.com/app/api.EpUpgradeAgt`

##### 请求信息：

```json
{
  "id": 974,
  "method": "EpUpgradeAgt",
  "system": {
    "ver": "1.0",
    "lang": "en",
    "userid": "1111111",
    "appkey": "APPKEY_xxxxxxxx",
    "time": 1447639497,
    "sign": "SIGN_xxxxxxxx"
  },
  "params": {
    "agt": "AGT_xxxxxxxx",
    "reboot": "1"
  }
}
```

##### 签名原始字符串：

```
method:EpUpgradeAgt, agt:AGT_xxxxxxxx, reboot:1, time:1447639497,userid:1111111, usertoken:UsERToKEN_xxxxxxxx,appkey:APPKEY_xxxxxxxx, apptoken:APPTOKEN_xxxxxxxx
```

##### 回复信息：

```json
{
  "id": 974,
  "code": 0,
  "message": "success"
}
```

**注意：**

由于升级操作是比较耗时的操作，跟网络原因也有关系，因此网络环境恶劣其时间可能会需要几分钟，因此该命令缺省(nonResp=1)
将不会等待设备升级完成才返回，而是立即返回。因此需要调用者间隔一段时间调用查询命令例如EpGetAllAgts去查询获取智慧中心的版本号，判断是否已经升级到最新版本。

如果nonResp=1并且reboot=0，则该命令将即返回，但又不会自动重启，因此将无法掌握智慧中心的升级状态，因此最好不要采用这种方式。

如果nonResp=0则表示需要等待智慧中心升级结果，则reboot最好不要等于1，因为智慧中心升级完成之后自动重启，将可能导致回应包无法发送出去。并且在nonResp=0的方式下，由于耗时较长，需要设置HTTP的请求等待时间为较长的时间，例如300s，否则HTTP请求可能会提早返回超时。

因此，我们推荐的方式有：

nonResp=1, reboot=1：不关注升级结果，命令下下去后，立即返回，缺省式。

nonResp=0, reboot=0:关注升级结果，升级完成之后，需手工调用EpRebootAgt执行重启命令，并且需要设置HTTP请求等待时间为较长的时间。

智慧中心的当前版本号请参考 EpGetAllAgts APl调用返回的智慧中心agt_ver 属性。


---

← [上一页: 4.5.11 SceneSet 触发场景](CloudAPI-4.5.11-SceneSet-触发场景) | [下一页: 4.5.13 EpRebootAgt 重启智慧中心](CloudAPI-4.5.13-EpRebootAgt-重启智慧中心)

[📋 返回目录](Home)