The view frame style wrapper class.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                Autodesk.Civil.DatabaseServices.StylesMassHaulViewStyle\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public sealed class MassHaulViewStyle : StyleBase
```

#### VB

```
Public NotInheritable Class MassHaulViewStyle
	Inherits StyleBase
```

#### C++

```
public ref class MassHaulViewStyle sealed : public StyleBase
```

The MassHaulViewStyle type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [BottomAxis](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/e354c192-6fb2-e26e-8756-5d70ed774fe2.htm) | Gets the style object that specifies display properties for masshual view bottom axes. |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [GraphStyle](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b33466bd-7cee-18be-a17b-99af4c4626d8.htm) | Gets the style object that specifies all display properties for masshual view graphs. |
|  | [GridStyle](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/238b9745-44d3-e0ac-593d-7a7b6aa074cb.htm) | Gets the style object that specifies display properties for masshual view grid. |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [LeftAxis](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/844ddab7-2253-4b97-070d-4078efb65714.htm) | Gets the style object that specifies display properties for masshual view left axes. |
|  | [MiddleAxis](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/bc861cae-65ce-9d7a-6b8f-cf1d1aadcf94.htm) | Gets the style object that specifies display properties for masshual view midlle axes. |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [RightAxis](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/d8654052-a641-37bc-19b5-a5b07e69f4c0.htm) | Gets the style object that specifies display properties for masshual view right axes. |
|  | [TopAxis](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/61b570a1-de40-f0b7-46ad-07d61bd0f1dc.htm) | Gets the style object that specifies display properties for masshual view top axes. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetDisplayStylePlan](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5514cccb-8fb0-e526-c408-bf2df6f42967.htm) | Gets the DisplayStyle object that specifies the masshual view component plan display color, layer, linetype, etc. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
