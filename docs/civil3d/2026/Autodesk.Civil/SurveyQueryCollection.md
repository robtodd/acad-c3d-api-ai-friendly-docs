This class is to encapsulate the read only collection for MetaQuery

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      Autodesk.CivilSurveyQueryCollection\
\
\
**Namespace:** [Autodesk.Civil](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class SurveyQueryCollection : DisposableWrapper,
	IEnumerable<SurveyQuery>
```

#### VB

```
Public NotInheritable Class SurveyQueryCollection
	Inherits DisposableWrapper
	Implements IEnumerable(Of SurveyQuery)
```

#### C++

```
public ref class SurveyQueryCollection sealed : public DisposableWrapper,
	IEnumerable<SurveyQuery^>
```

The SurveyQueryCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1d36f50e-a560-bcca-207f-d23ea15b89ad.htm) | Gets the number of SurveyQuery objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b6b8b52b-a05d-626f-dc53-ad859cb7e822.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e3eed3dd-1f8d-b3e2-251d-4eadbbfeccad.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumertor which can be use to enumerate this collection. |
|  | [GetItem(Guid)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/194ed1b2-48db-b46d-112d-ebb8e3f8996c.htm) | Find the meta query for the specified query guid. |
|  | [GetItem(String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/b394fea3-33ec-b809-7edb-2d455d041521.htm) | Find the meta query list for the specified query name. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/e91c0e7c-4ee7-8fa9-9066-b73fd91d6fa8.htm) | Implement the method declare in IEnumerable interface. This method return an enumertor which can be use to enumerate this collection. |

## See Also

#### Reference

[Autodesk.Civil Namespace](_index.md)
