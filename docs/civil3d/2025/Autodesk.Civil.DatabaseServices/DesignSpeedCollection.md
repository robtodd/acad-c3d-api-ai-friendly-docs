A collection of DesignSpeed objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]\
    Autodesk.Civil.DatabaseServicesDesignSpeedCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class DesignSpeedCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>],
	IEnumerable<DesignSpeed>
```

#### VB

```
Public NotInheritable Class DesignSpeedCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>]
	Implements IEnumerable(Of DesignSpeed)
```

#### C++

```
public ref class DesignSpeedCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbAlignment>],
	IEnumerable<DesignSpeed^>
```

The DesignSpeedCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9abe1cd2-5f9f-cd03-dd32-146546624577.htm) | Gets the number of DesignSpeed objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/b3b4438f-528c-5cb3-4b21-8802a18843a4.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6c4abbef-e311-541b-f23f-5ce97f2c87d1.htm) | Adds a DesignSpeed to the collection for the given Station value. |
|  | [GetDesignSpeed](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/10f6203c-3776-84e2-5a28-20a9a950750b.htm) | Gets the DesignSpeed object in the collection by raw Station value. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/6ffd7a48-7ed6-a688-2ca1-2763b7a1ef6a.htm) | Implements the method declared in the IEnumerable<T> interface. This method return an enumertor which can be used to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/894e7f16-a218-861e-3a7b-3013545bdb99.htm) | Implements the method declared in the IEnumerable interface. This method return an enumertor which can be used to enumerate this collection. |
|  | [Remove(Double)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/16701c44-3ecd-458c-a769-9a7b460a1f53.htm) | Removes a DesignSpeed from the collection by raw Station value. |
|  | [Remove(Int32)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ab4872f5-1e8c-04cf-9c89-6ae68883baf3.htm) | Removes a DesignSpeed from the collection at the given index. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
