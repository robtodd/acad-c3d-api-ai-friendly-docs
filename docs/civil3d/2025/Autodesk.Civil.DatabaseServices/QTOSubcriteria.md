This class defines sub criteria used to define QTO material.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesQTOSubcriteria\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class QTOSubcriteria : IEnumerable<QTOMaterialItem>,
	IDisposable
```

#### VB

```
Public NotInheritable Class QTOSubcriteria
	Implements IEnumerable(Of QTOMaterialItem), IDisposable
```

#### C++

```
public ref class QTOSubcriteria sealed : IEnumerable<QTOMaterialItem^>,
	IDisposable
```

The QTOSubcriteria type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/928bf67d-867c-ed21-f67b-6394de94dd59.htm) | Gets the count of material items. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/97ba6335-8d78-4618-bc3b-a448a3eefc53.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8db8e5f0-90fc-3b89-d4e8-ca5b4e38ed0c.htm) |  |
|  | [MaterialGuid](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/1385eaee-39ad-abf5-fc63-8aa42effcfcd.htm) | Gets the GUID of its parent material. |
|  | [MaterialListGuid](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/7e628caf-f052-797b-41f2-4114ebc6a6bd.htm) | Gets the GUID of its parent material list. |
|  | [Name](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/fea2b638-5310-1b19-c2ab-539a298edbe5.htm) | Gets or sets the name. |
|  | [SampleLineGroupId](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/37fbd954-43e5-edff-2058-78fe68a5e03f.htm) | Gets the ObjectId of the sample line group. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cfc48888-62df-463b-d4e5-a02c7ed7b4f7.htm) | Adds a material item with the sampled surface to the sub criteria. |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6dbddae8-cb07-1cef-34e8-aa002ee9c7dd.htm) | Releases all resources used by the QTOSubcriteria |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6c28d83c-c982-e68f-f99e-9bdea9bb0e2e.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/56af3ed7-4230-4391-058f-cbb228cefbae.htm) | Implement the method declare in IEnumerable interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [Remove(QTOMaterialItem)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/38abc9a4-e146-3ce0-5bb8-09fa1c0caafc.htm) | Removes a material item from the sub criteria. |
|  | [Remove(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/95aae7d3-585f-e864-d21e-4f179f142a0e.htm) | Removes a material item specified by name from the sub criteria. |
|  | [RemoveAt](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9a1d8772-8252-5907-87f6-e3f69562688b.htm) | Removes a material item specified by index from the sub criteria. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
