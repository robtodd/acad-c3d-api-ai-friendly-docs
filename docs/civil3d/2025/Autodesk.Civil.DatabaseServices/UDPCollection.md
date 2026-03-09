This class encapsulates a collection of [UDP](UDP.md) objects.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesUDPCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public class UDPCollection : IEnumerable<UDP>
```

#### VB

```
Public Class UDPCollection
	Implements IEnumerable(Of UDP)
```

#### C++

```
public ref class UDPCollection : IEnumerable<UDP^>
```

The UDPCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/0e3ff2fd-780f-2581-3935-1309e1b66161.htm) | Gets the number of UDP objects in the collection. |
|  | [ItemGuid](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/2bc4be2c-57f6-2ebd-6c05-616a2601114c.htm) |  |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/f951d72a-5227-02ff-867e-16c41aa82151.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3e4aa5b6-ee55-d4ca-d196-985f52b627e4.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Contains](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/18935d9f-71ee-afc3-31cd-dbbf1fe3e25a.htm) | Gets whether the collection contains a given UDP. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/8988bb6f-a0df-2b5f-c162-4ffa465ab6c8.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator which can be used to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a07d5bbc-54ff-7778-d94f-dc2a92e628c3.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator which can be used to enumerate this collection. |
|  | [ToArray](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/294e80ae-7a53-5704-c95a-ea61b61e5298.htm) | Copies the UDP objects in the collection to a new array. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
