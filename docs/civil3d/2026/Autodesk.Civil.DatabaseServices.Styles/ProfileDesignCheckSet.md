A collection of profile design checks, which can be applied to an alignment.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      RXObject\
        Drawable\
          DBObject\
            [Autodesk.Civil.DatabaseServicesDBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)\
              [Autodesk.Civil.DatabaseServices.StylesStyleBase](StyleBase.md)\
                [Autodesk.Civil.DatabaseServices.StylesAlignmentDesignCheckSet](AlignmentDesignCheckSet.md)\
                  Autodesk.Civil.DatabaseServices.StylesProfileDesignCheckSet\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices.Styles](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public sealed class ProfileDesignCheckSet : AlignmentDesignCheckSet
```

#### VB

```
Public NotInheritable Class ProfileDesignCheckSet
	Inherits AlignmentDesignCheckSet
```

#### C++

```
public ref class ProfileDesignCheckSet sealed : public AlignmentDesignCheckSet
```

The ProfileDesignCheckSet type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Application](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f85d82b8-ee0e-aad0-e206-59b3ca466dfb.htm) | Gets the Application associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [CreateBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1179ac4a-7c00-621c-b8e6-095957e502c4.htm) | Gets or Sets the "Created by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateCreated](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/cf920906-27f1-f000-c883-c653a0f53715.htm) | Gets the "Date created" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [DateModified](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a71dd911-26ea-71ab-9d32-14b339d8ab33.htm) | Gets the "Date modified" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Description](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/382b5594-e8ce-5125-679e-79053902c674.htm) | Gets or sets the description.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [Document](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/872a64f4-e143-849d-43bd-302528e0cbac.htm) | Gets the Document associated with the DBObject. Not implemented.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [IsUsed](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/1a75c963-badb-6408-4c7d-4ced62451b84.htm) | Gets whether the style is used by other objects in the current drawing.  (Inherited from [DBObject](../Autodesk.Civil.DatabaseServices/DBObject.md)) |
|  | [ModifiedBy](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ba8986c2-24cf-5f8f-8eff-4ed49b9fbc13.htm) | Gets the "Modified by" string for the style. (Inherited from [StyleBase](StyleBase.md)) |
|  | [Name](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/95ddfb29-1f21-cb76-e3d5-a3a94d376332.htm) | Sets the "Name" string for the style. (Inherited from [StyleBase](StyleBase.md)) |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [AddDesignCheck(AlignmentDesignCheckType, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/669e4041-5817-f7e0-f959-0049b96c4584.htm) | This function is just used to override the base class's function, and will be removed in MadRiver version. |
|  | [AddDesignCheck(ProfileDesignCheckType, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/80b46ba6-906f-d0b0-e170-382a47ae362c.htm) | Add one design check into this ProfileDesignCheckSet. |
|  | [CopyAsSibling](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/df096840-3077-60d3-8091-c960eaad5cfd.htm) | Copy the current style and add it to the parent node as a sibling.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [ExportTo(Database, StyleConflictResolverType)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/2efdddc4-7813-8c83-fa66-315b3a895ca7.htm) | Exports the current style to another drawing.  (Inherited from [StyleBase](StyleBase.md)) |
|  | [GetAllDesignChecks](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4bef0946-8f48-fde4-15ca-55e8439ae725.htm) | Gets all design checks in this ProfileDesignCheckSet. |
|  | [GetCurveDesignCheckType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/726538b0-194a-5e52-ff63-70c34034c30f.htm) | This function will get the curve design check type. |
|  | [RemoveAllDesignCheck](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/00b76484-753c-8220-5a43-c06b0a175753.htm) | Remove all design checks from this ProfileDesignCheckSet. |
|  | [RemoveDesignCheck(AlignmentDesignCheck)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/c29d917a-e187-70df-b1f6-cd5843377c08.htm) | This function is just used to override the base class's function, and will be removed in MadRiver version. |
|  | [RemoveDesignCheck(ProfileDesignCheck)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ab0d6205-5493-f08d-a3b2-93c620671449.htm) | Remove one design check from this ProfileDesignCheckSet. |
|  | [RemoveDesignCheck(AlignmentDesignCheckType, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ef95b427-a199-d5e9-70ed-d38ef7244ea6.htm) | This function is just used to override the base class's function, and will be removed in MadRiver version. |
|  | [RemoveDesignCheck(ProfileDesignCheckType, String)](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/ed53322c-8aa9-8deb-6bb2-6a434a48e2b6.htm) | Remove one design check from this ProfileDesignCheckSet. |
|  | [SetCurveDesignCheckType](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a3c6379e-4f2e-9fd8-5604-06e0fdc7c418.htm) | This function will set the curve design check type. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices.Styles Namespace](_index.md)
