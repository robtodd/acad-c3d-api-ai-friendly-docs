A collection of Assembly objects.

## Inheritance Hierarchy

SystemObject\
  [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>]\
    Autodesk.Civil.DatabaseServicesAssemblyCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class AssemblyCollection : [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>],
	IEnumerable<ObjectId>
```

#### VB

```
Public NotInheritable Class AssemblyCollection
	Inherits [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>]
	Implements IEnumerable(Of ObjectId)
```

#### C++

```
public ref class AssemblyCollection sealed : public [T:Autodesk.Civil.CivilWrapper<AcDbDatabase>],
	IEnumerable<ObjectId>
```

The AssemblyCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/a6ada70d-e0f8-619c-51ec-78291f36af0c.htm) | Gets the number of Assembly objects in the collection. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/919bead1-3e1b-556e-c80c-f92da0175722.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/be188b19-4146-603f-6a30-5b30ea2fc34a.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Add(String, AssemblyType, Point3d)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5e810ece-da90-6f2b-091f-8652afe72a6d.htm) | Adds an Assembly object to the AssemblyCollection. |
|  | [Add(String, AssemblyType, Point3d, ObjectId, ObjectId)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf7f3144-09b3-bc24-5c09-bc62f9547d58.htm) | Adds an Assembly object to the AssemblyCollection. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/399f868e-04cb-4a12-89a6-f6fa2c761adc.htm) | Implement the method declare in IEnumerable interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/ca6e54eb-7d4a-91db-10fe-8d71f1bccba1.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumerator which can be use to enumerate this collection. |
|  | [ImportAssembly(String, Database, String, Point3d)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/9f0bef89-afff-6451-e343-9799e9bc9791.htm) | Imports an Assembly object from a database with the name of source assembly. |
|  | [ImportAssembly(String, String, String, Point3d)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3342ec52-1c83-d5bd-3e3b-a74a33ebc637.htm) | Imports an Assembly object from an atc file specified by its itemId. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
