This class encapsulates a collection of SubassemblyTargetInfo objects.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      Autodesk.Civil.DatabaseServicesSubassemblyTargetInfoCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class SubassemblyTargetInfoCollection : DisposableWrapper,
	IEnumerable<SubassemblyTargetInfo>
```

#### VB

```
Public Class SubassemblyTargetInfoCollection
	Inherits DisposableWrapper
	Implements IEnumerable(Of SubassemblyTargetInfo)
```

#### C++

```
public ref class SubassemblyTargetInfoCollection : public DisposableWrapper,
	IEnumerable<SubassemblyTargetInfo^>
```

The SubassemblyTargetInfoCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6b766d9e-505a-8536-4393-4f6f50ec99a1.htm) | Gets the count of SubassemblyTargetInfo objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b543ebe9-ca34-88cb-4483-a6a6dda1d8aa.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/39e5f142-5674-8f74-57da-4a340079f37d.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumerator for this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/8a0193ed-bdeb-7d22-795a-7fac7afa58b3.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumerator for this collection. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
