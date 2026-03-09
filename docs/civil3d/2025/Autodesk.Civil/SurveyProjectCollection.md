This class encapsulates the read-only collection for projects.
From this class, you can get the current survey project or find a specific survey project

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      Autodesk.CivilSurveyProjectCollection\
\
\
**Namespace:** [Autodesk.Civil](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.7.0.1276

## Syntax

#### C#

```
public sealed class SurveyProjectCollection : DisposableWrapper,
	IEnumerable<SurveyProject>
```

#### VB

```
Public NotInheritable Class SurveyProjectCollection
	Inherits DisposableWrapper
	Implements IEnumerable(Of SurveyProject)
```

#### C++

```
public ref class SurveyProjectCollection sealed : public DisposableWrapper,
	IEnumerable<SurveyProject^>
```

The SurveyProjectCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/de1029eb-89a4-8574-ee4c-2eebf598669e.htm) | Gets the number of SurveyProject objects in the collection. |
|  | [Item](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/de21c523-7561-7cef-9e31-c8fabba310d8.htm) |  |
|  | [WorkingFolder](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/3e83a9eb-b0b3-68d4-55f4-be436092145d.htm) | Get or sets the working folder for survey projects. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [GetCurrentProject](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5f878dc8-0418-98a7-0026-d86fe28e7034.htm) | Gets the current survey project. |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/cf08cf4d-e24e-a420-0263-85e4cf26110b.htm) | Implements the method declared in the IEnumerable<T> interface. This method returns an enumertor which can be used to enumerate this collection. |
|  | [GetItem(Guid)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/889308b0-bd87-c300-17b2-c48bb612c2f1.htm) | Find the survey project for the specified project GUID. |
|  | [GetItem(String)](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/84cb3cca-9cac-b888-5bf5-424e4035e5ed.htm) | Finds the survey project for the specified project path. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2025/ENU/Civil3D-API/files/html/5f07e779-65a6-d59f-a6eb-67d0060fdff2.htm) | Implements the method declared in the IEnumerable interface. This method returns an enumertor which can be use to enumerate this collection. |

## See Also

#### Reference

[Autodesk.Civil Namespace](_index.md)
