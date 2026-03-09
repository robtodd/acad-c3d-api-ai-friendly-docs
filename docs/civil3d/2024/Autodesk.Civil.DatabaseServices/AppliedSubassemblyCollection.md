Collection of AppliedSubassembly objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]\
    Autodesk.Civil.DatabaseServicesAppliedSubassemblyCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class AppliedSubassemblyCollection : [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<AppliedSubassembly>
```

#### VB

```
Public NotInheritable Class AppliedSubassemblyCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>]
	Implements IEnumerable(Of AppliedSubassembly)
```

#### C++

```
public ref class AppliedSubassemblyCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AeccDbCorridor>],
	IEnumerable<AppliedSubassembly^>
```

The AppliedSubassemblyCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CorridorId](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/da3dbff3-3bcc-b423-ddf1-21c83cb5c612.htm) | Gets the ID of the parent Corridor. |
|  | [Count](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/55edaf25-037f-d6fb-dda0-502056a12103.htm) | Gets the number of AppliedSubassembly objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f9a55163-58df-42d4-0ad3-2b3d2d256c96.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/25317956-eb25-ce1f-03ad-1e09c7530e09.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumertor which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/eac57ce5-96b9-546c-74dc-4ca5c5d8bfdd.htm) | Implement the method declare in IEnumerable interface. This method return an enumertor which can be use to enumerate this collection. |
|  | [ObjectIds](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/016ec384-6ba5-4b42-5153-f4bddc0df890.htm) | Gets an array of AppliedSubassemblies' ObjectIds. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
